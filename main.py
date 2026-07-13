#!/usr/bin/env python3
"""Shared beginner AI project engine (v2 — demo + live camera/mic).

Reads meta.json in the same folder to configure each project.
Supports:
  - Demo samples (built-in images / audio / text)
  - File path or typed text
  - Live camera (OpenCV) for vision projects
  - Live microphone (sounddevice) for audio/voice projects
  - Optional speech-to-text (SpeechRecognition) for voice-text projects

Missing hardware/packages never crash the program: you get a clear message
and can fall back to demo or typed input.
"""
from __future__ import annotations

# --- Standard library (always available with Python) ---
import csv          # write simple result tables
import json         # read meta.json and save portfolio state
import math         # distance math for nearest-neighbor classify
import os           # environment flags (PORTFOLIO_AUTO_LIVE for automated tests)
import random       # AI rock-paper-scissors and tiny-net weights
import struct       # unpack raw WAV sample bytes
import sys          # exit codes / version checks if needed
import time         # short delays for camera preview
import wave         # read/write WAV audio files
from datetime import datetime  # timestamps on reports
from pathlib import Path       # safe file paths on Windows/Mac/Linux

# When set to 1/true/yes: camera snaps immediately, mic is short, speech uses
# PORTFOLIO_SPEECH_TEXT or a safe typed fallback (for automated testing).
AUTO_LIVE = os.environ.get("PORTFOLIO_AUTO_LIVE", "").strip().lower() in {
    "1",
    "true",
    "yes",
    "y",
}

# --- Project folder layout ---
ROOT = Path(__file__).resolve().parent          # this project's folder
SAMPLE = ROOT / "sample_data"                   # demo images / wav / text
OUT = ROOT / "output"                           # results, captures, reports
CAMERA_CAPTURE = OUT / "camera_capture.png"     # last webcam still
MIC_CAPTURE = OUT / "mic_capture.wav"           # last microphone clip

# --- Load per-project settings from meta.json ---
META = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
LABELS = META.get("labels", [])                 # class names, e.g. happy/sad
DEMO_MAP = META.get("demo_map", {})             # kid-friendly label meanings
KIND = META.get("kind", "vision_class")         # which mini-app behavior
TITLE = META.get("title", "AI Project")
SUMMARY = META.get("summary", "Beginner AI teaching demo.")
CONCEPT = META.get("concept", "AI basics")

# --- Optional third-party packages (soft imports) ---
try:
    from PIL import Image, ImageDraw  # image load / simple drawing
except ImportError:
    Image = None
    ImageDraw = None

try:
    import cv2  # OpenCV — real webcam
except ImportError:
    cv2 = None

try:
    import numpy as np  # arrays for mic samples and camera conversion
except ImportError:
    np = None

try:
    import sounddevice as sd  # live microphone recording
except ImportError:
    sd = None

try:
    import speech_recognition as sr  # optional speech → text
except ImportError:
    sr = None


# Kinds that benefit from a live webcam still photo
VISION_KINDS = {
    "vision_class",
    "vision_gesture",
    "vision_overlay",
    "vision_count",
    "vision_motion",
    "vision_measure",
    "vision_match",
    "vision_match_db",
    "tf_emotion",
    "tf_sketch",
    "music_gesture",
    "game_gesture",
}

# Kinds that benefit from a live microphone clip
AUDIO_KINDS = {
    "audio_class",
    "auth_voice",
}

# Kinds that want spoken words turned into text (or typed fallback)
SPEECH_TEXT_KINDS = {
    "assistant",
    "translate",
    "notepad",
    "command_sim",
    "chatbot",
    "qa",
    "writing",
    "text_class",
    "persona_chat",
    "tutor",
    "prompt_arena",
    "health",
    "summarize",
}


def ask(prompt: str) -> str:
    """Read one line from the keyboard (stripped of spaces)."""
    return input(prompt).strip()


def ensure_out() -> None:
    """Create the output folder if it does not exist yet."""
    OUT.mkdir(parents=True, exist_ok=True)


def package_status() -> dict[str, bool]:
    """Report which optional live packages are installed."""
    return {
        "Pillow": Image is not None,
        "OpenCV (camera)": cv2 is not None,
        "NumPy": np is not None,
        "sounddevice (mic)": sd is not None,
        "SpeechRecognition": sr is not None,
    }


def print_live_status() -> None:
    """Show students which live tools are ready."""
    print("Live tools:")
    for name, ok in package_status().items():
        print(f"  [{'OK' if ok else '--'}] {name}")
    if cv2 is None:
        print("  Tip: pip install opencv-python   → enables Camera mode")
    if sd is None:
        print("  Tip: pip install sounddevice numpy → enables Mic record")
    if sr is None:
        print("  Tip: pip install SpeechRecognition → enables Speech-to-text")


# ---------------------------------------------------------------------------
# Feature extractors (image / audio / text → small number dictionaries)
# ---------------------------------------------------------------------------

def load_image_features(path: Path) -> dict:
    """Turn an image file into simple color/brightness/edge features."""
    if Image is None:
        # Fallback when Pillow is missing: fake numbers from the file name
        seed = sum(path.name.encode()) % 100 / 100.0
        return {"mean": seed, "r": seed, "g": seed * 0.8, "b": seed * 0.6, "edge": seed * 0.2}
    img = Image.open(path).convert("RGB").resize((32, 32))
    px = list(img.getdata())
    n = max(1, len(px))
    r = sum(p[0] for p in px) / n / 255.0
    g = sum(p[1] for p in px) / n / 255.0
    b = sum(p[2] for p in px) / n / 255.0
    gray = [(p[0] + p[1] + p[2]) / 3 / 255.0 for p in px]
    mean = sum(gray) / n
    edge = sum(abs(gray[i] - gray[i - 1]) for i in range(1, n)) / n
    return {"mean": mean, "r": r, "g": g, "b": b, "edge": edge}


def load_audio_features(path: Path) -> dict:
    """Turn a WAV file into loudness / zero-crossing / band features."""
    try:
        with wave.open(str(path), "rb") as w:
            frames = w.readframes(w.getnframes())
            n = len(frames) // 2
            if n <= 0:
                return {"mean": 0.0, "zcr": 0.0, "low": 0.0, "high": 0.0}
            samples = struct.unpack("<" + "h" * n, frames)
            vals = [abs(s) / 32768.0 for s in samples] or [0.0]
            mean = sum(vals) / len(vals)
            zc = sum(
                1
                for i in range(1, len(samples))
                if (samples[i - 1] >= 0) != (samples[i] >= 0)
            )
            zcr = zc / max(1, len(samples))
            half = max(1, len(vals) // 2)
            low = sum(vals[:half]) / half
            high = sum(vals[half:]) / max(1, len(vals) - half)
            return {"mean": mean, "zcr": zcr, "low": low, "high": high}
    except Exception:
        return {"mean": 0.1, "zcr": 0.1, "low": 0.1, "high": 0.1}


def text_features(text: str) -> dict:
    """Turn free text into simple word-bucket scores (happy/sad/spam/school)."""
    words = text.lower().split()
    n = max(1, len(words))
    happy = {"happy", "love", "great", "amazing", "good", "smile", "joy"}
    sad = {"sad", "bad", "worst", "hate", "terrible", "cry", "angry"}
    spam = {"free", "win", "prize", "click", "offer", "buy", "urgent"}
    school = {"school", "exam", "class", "teacher", "holiday", "timing", "bell"}
    return {
        "len": min(1.0, len(words) / 50.0),
        "happy": sum(w in happy for w in words) / n,
        "sad": sum(w in sad for w in words) / n,
        "spam": sum(w in spam for w in words) / n,
        "school": sum(w in school for w in words) / n,
    }


def feat_dist(a: dict, b: dict) -> float:
    """Euclidean distance between two feature dictionaries."""
    keys = sorted(set(a) | set(b))
    return math.sqrt(sum((a.get(k, 0.0) - b.get(k, 0.0)) ** 2 for k in keys))


def collect_training():
    """Load every labeled sample under sample_data/<label>/."""
    rows = []
    for lab in LABELS:
        folder = SAMPLE / lab
        if not folder.exists():
            continue
        for path in sorted(folder.glob("*")):
            suf = path.suffix.lower()
            if suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
                rows.append((lab, load_image_features(path), path))
            elif suf == ".wav":
                rows.append((lab, load_audio_features(path), path))
            elif suf in {".txt", ".md", ".csv"}:
                rows.append(
                    (
                        lab,
                        text_features(path.read_text(encoding="utf-8", errors="ignore")),
                        path,
                    )
                )
    return rows


def classify(features, training):
    """Nearest-neighbor label + confidence (teaching-friendly, not production AI)."""
    if not training:
        if features.get("spam", 0) > 0.05 and "spam" in LABELS:
            return "spam", 0.6, "rule"
        if features.get("sad", 0) > features.get("happy", 0) and "sad" in LABELS:
            return "sad", 0.6, "rule"
        return (LABELS[0] if LABELS else "unknown"), 0.55, "rule"
    best_lab, best_d, best_name, second = "unknown", 1e9, "", 1e9
    for lab, feats, path in training:
        d = feat_dist(features, feats)
        if d < best_d:
            second = best_d
            best_d, best_lab, best_name = d, lab, path.name
        elif d < second:
            second = d
    conf = (
        0.99
        if best_d <= 1e-12
        else max(0.55, min(0.99, second / (best_d + second + 1e-9)))
    )
    return best_lab, conf, best_name


def tiny_net_scores(features):
    """Tiny fake 'neural net' scores for TensorFlow-themed teaching projects."""
    vec = [
        features.get(k, 0.0)
        for k in (
            "mean", "r", "g", "b", "edge", "zcr", "low", "high",
            "happy", "sad", "spam", "school", "len",
        )
    ]
    while len(vec) < 13:
        vec.append(0.0)
    scores = {}
    for i, lab in enumerate(LABELS):
        random.seed(100 + i)
        w = [random.uniform(-1, 1) for _ in vec]
        bias = (sum(ord(c) for c in lab) % 7) / 10.0
        scores[lab] = sum(a * b for a, b in zip(vec, w)) + bias
    if "angry" in scores and features.get("r", 0) > 0.45:
        scores["angry"] += 0.5
    if "sad" in scores and features.get("b", 0) > 0.4:
        scores["sad"] += 0.4
    if "calm" in scores and features.get("g", 0) > 0.4:
        scores["calm"] += 0.4
    if "happy" in scores and features.get("mean", 0) > 0.55:
        scores["happy"] += 0.35
    if "star" in scores and features.get("mean", 0) > 0.5:
        scores["star"] += 0.2
    if "car" in scores and features.get("edge", 0) > 0.08:
        scores["car"] += 0.15
    return scores


# ---------------------------------------------------------------------------
# LIVE: webcam capture (OpenCV)
# ---------------------------------------------------------------------------

def open_camera():
    """Try several Windows camera backends until one gives frames."""
    if cv2 is None:
        raise RuntimeError(
            "OpenCV is not installed. Run:\n"
            "  python -m pip install opencv-python"
        )
    backends = []
    if hasattr(cv2, "CAP_DSHOW"):
        backends.append(("DSHOW", cv2.CAP_DSHOW))
    if hasattr(cv2, "CAP_MSMF"):
        backends.append(("MSMF", cv2.CAP_MSMF))
    backends.append(("ANY", cv2.CAP_ANY))
    tried = []
    for name, backend in backends:
        for index in (0, 1):
            cap = cv2.VideoCapture(index, backend)
            if cap is not None and cap.isOpened():
                ok, frame = cap.read()
                if ok and frame is not None:
                    return cv2, cap, f"{name}:index{index}"
                cap.release()
            tried.append(f"{name}:{index}")
    raise RuntimeError("Could not open webcam. Tried: " + "; ".join(tried))


def capture_from_camera(prompt: str = "SPACE=snap  Q=quit") -> Path:
    """Open the webcam, let the user snap a photo, save PNG under output/."""
    cv2_mod, cap, opened_as = open_camera()
    ensure_out()
    print("Camera opened:", opened_as)
    print(prompt)
    frame = None
    use_gui = True

    # Automated / CI mode: grab the first good frame and save (no GUI wait).
    if AUTO_LIVE:
        print("AUTO_LIVE=1: snapping first good frame...")
        start = time.time()
        try:
            while time.time() - start < 5:
                ok, img = cap.read()
                if ok and img is not None:
                    frame = img
                    break
                time.sleep(0.05)
        finally:
            cap.release()
        if frame is None:
            raise RuntimeError("AUTO_LIVE camera: no frame arrived.")
    else:
        print("Look at the camera. Press SPACE in the preview window (or wait ~12s).")
        window = "AI Portfolio Camera"
        try:
            cv2_mod.namedWindow(window, cv2_mod.WINDOW_NORMAL)
            cv2_mod.resizeWindow(window, 720, 540)
        except Exception:
            use_gui = False
            print("Preview window unavailable. Auto-capture in 3 seconds...")
            time.sleep(3)

        start = time.time()
        try:
            while True:
                ok, img = cap.read()
                if not ok or img is None:
                    if time.time() - start > 4:
                        raise RuntimeError("Camera opened but no frames arrived.")
                    continue
                display = img.copy()
                h, w = display.shape[:2]
                # Guide box - center region where the subject should be
                x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)
                cv2_mod.rectangle(display, (x0, y0), (x1, y1), (0, 255, 0), 2)
                cv2_mod.putText(
                    display,
                    prompt[:40],
                    (20, 30),
                    cv2_mod.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2,
                )
                if use_gui:
                    cv2_mod.imshow(window, display)
                    key = cv2_mod.waitKey(1) & 0xFF
                    if key in (ord(" "), 13):  # space or enter
                        frame = img
                        break
                    if key in (ord("q"), 27):
                        raise RuntimeError("Camera capture cancelled.")
                else:
                    frame = img
                    break
                # Safety auto-snap after 12 seconds so demos never hang forever
                if time.time() - start > 12:
                    frame = img
                    print("Auto-snapped after timeout.")
                    break
        finally:
            cap.release()
            if use_gui:
                try:
                    cv2_mod.destroyWindow(window)
                except Exception:
                    pass
                try:
                    cv2_mod.destroyAllWindows()
                except Exception:
                    pass

    if frame is None:
        raise RuntimeError("No camera frame captured.")

    # Crop to the guide box and convert BGR → RGB for Pillow / PNG
    h, w = frame.shape[:2]
    x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)
    crop = frame[y0:y1, x0:x1]
    rgb = cv2_mod.cvtColor(crop, cv2_mod.COLOR_BGR2RGB)
    if Image is not None:
        Image.fromarray(rgb).save(CAMERA_CAPTURE)
    else:
        # Save with OpenCV if Pillow missing
        cv2_mod.imwrite(str(CAMERA_CAPTURE), crop)
    print("Camera photo saved:", CAMERA_CAPTURE)
    return CAMERA_CAPTURE


# ---------------------------------------------------------------------------
# LIVE: microphone record + optional speech-to-text
# ---------------------------------------------------------------------------

def record_microphone(seconds: float = 3.0, path: Path | None = None) -> Path:
    """Record mono 16-bit WAV from the default microphone."""
    if sd is None or np is None:
        raise RuntimeError(
            "Microphone packages missing. Run:\n"
            "  python -m pip install sounddevice numpy"
        )
    ensure_out()
    out = path or MIC_CAPTURE
    sample_rate = 16000
    if AUTO_LIVE:
        seconds = min(float(seconds), 0.6)
    print(f"Recording {seconds:.1f}s from microphone... Speak now!")
    audio = sd.rec(
        int(seconds * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32",
    )
    sd.wait()
    # Convert float -1..1 to int16 PCM and write a standard WAV
    pcm = np.clip(audio.flatten(), -1.0, 1.0)
    pcm_i16 = (pcm * 32767.0).astype(np.int16)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        w.writeframes(pcm_i16.tobytes())
    print("Mic clip saved:", out)
    return out


def speech_to_text(seconds: float = 4.0) -> str:
    """Listen on the mic and return recognized text (Google web API if online).

    Falls back to typed input if SpeechRecognition/mic is unavailable.
    """
    # Automated test / offline scripted path
    if AUTO_LIVE:
        forced = os.environ.get("PORTFOLIO_SPEECH_TEXT", "").strip()
        if forced:
            print("AUTO_LIVE speech text:", forced)
            try:
                record_microphone(seconds=min(0.5, seconds))
            except Exception:
                pass
            return forced
        print("AUTO_LIVE: using typed fallback (set PORTFOLIO_SPEECH_TEXT to override)")
        return ask("Type what you would say: ")

    if sr is None:
        print("SpeechRecognition not installed - type instead.")
        print("  pip install SpeechRecognition")
        return ask("Type what you would say: ")

    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print(f"Listening (~{seconds:.0f}s)... Speak clearly.")
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
            audio = recognizer.listen(source, timeout=seconds + 2, phrase_time_limit=seconds)
        try:
            text = recognizer.recognize_google(audio)
            print("Heard:", text)
            return text
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return ask("Type what you said: ")
        except sr.RequestError as exc:
            print("Speech service error:", exc)
            return ask("Type what you said: ")
    except Exception as exc:
        # Microphone access often needs PyAudio; offer record+type path
        print("Live speech failed:", exc)
        print("Tip: pip install SpeechRecognition pyaudio   (or type below)")
        try:
            # Still capture a WAV for feature-based projects
            record_microphone(seconds=min(3.0, seconds))
        except Exception:
            pass
        return ask("Type what you would say: ")


def pick_sample(training):
    """Let the user choose a numbered demo sample."""
    if not training:
        print("No samples. Run: python generate_samples.py")
        return None
    for i, (_, _, path) in enumerate(training, 1):
        print(f"  {i}) {path.name}")
    raw = ask("Sample number: ")
    if raw.isdigit() and 1 <= int(raw) <= len(training):
        return training[int(raw) - 1]
    return training[0]


def save_result(source, lab, conf):
    """Write the last prediction to output/last_result.csv."""
    ensure_out()
    with (OUT / "last_result.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["source", "label", "confidence"])
        w.writerow([source, lab, conf])


def print_result(source, lab, conf, nearest, features):
    """Shared pretty printer for classification results."""
    print("")
    print("RESULT")
    print("------")
    print("Source:", source)
    print("Prediction:", lab)
    print(f"Confidence: {conf:.0%}")
    print("Detail:", nearest)
    print("Meaning:", DEMO_MAP.get(lab, lab))
    print("Features:", features)
    save_result(source, lab, conf)
    print("Kid meaning:", SUMMARY)


def classify_path_or_features(path: Path | None, features: dict | None, training, source: str):
    """Classify either a media path or ready-made features and print RESULT."""
    if features is None and path is not None:
        suf = path.suffix.lower()
        if suf == ".wav":
            features = load_audio_features(path)
        elif suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
            features = load_image_features(path)
        else:
            features = text_features(path.read_text(encoding="utf-8", errors="ignore"))
    if features is None:
        features = {}
    if KIND in ("tf_emotion", "tf_sketch"):
        scores = tiny_net_scores(features)
        lab = max(scores, key=scores.get)
        m = max(scores.values())
        exps = {k: math.exp(v - m) for k, v in scores.items()}
        conf = exps[lab] / max(1e-9, sum(exps.values()))
        nearest = "tiny-net"
        print("Scores:", {k: round(v, 3) for k, v in scores.items()})
    else:
        lab, conf, nearest = classify(features, training)
    print_result(source, lab, conf, nearest, features)
    return lab, conf


# ---------------------------------------------------------------------------
# Portfolio checklist mini-app
# ---------------------------------------------------------------------------

def run_portfolio():
    """Checklist / notes for a range of projects (portfolio builders)."""
    start, end = META.get("range", [1, 9])
    state_path = OUT / "portfolio_state.json"

    def load():
        if state_path.exists():
            return json.loads(state_path.read_text(encoding="utf-8"))
        return {"done": {}, "notes": {}}

    def save(st):
        ensure_out()
        state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")

    st = load()
    print(TITLE)
    print("Checklist for projects", start, "to", end)
    print("1) Mark done  2) Show checklist  3) Summary report  4) Quit")
    c = ask("Choose: ")
    if c == "1":
        n = ask(f"Project number ({start}-{end}): ")
        if n.isdigit() and start <= int(n) <= end:
            st["done"][n] = True
            st["notes"][n] = ask("Short note: ")
            save(st)
            print("Saved.")
        else:
            print("Invalid")
    elif c == "2":
        for i in range(start, end + 1):
            flag = "[x]" if st["done"].get(str(i)) else "[ ]"
            note = st["notes"].get(str(i), "")
            print(f"{flag} Project {i}: {note}")
    elif c == "3":
        done = sum(1 for i in range(start, end + 1) if st["done"].get(str(i)))
        total = end - start + 1
        ensure_out()
        report = OUT / "summary_report.txt"
        lines = [
            f"Portfolio summary - {TITLE}",
            f"Date: {datetime.now().isoformat(timespec='seconds')}",
            f"Completed: {done}/{total}",
            "",
        ]
        for i in range(start, end + 1):
            flag = "DONE" if st["done"].get(str(i)) else "TODO"
            note = st["notes"].get(str(i), "")
            lines.append(f"{flag} Project {i} - {note}")
        report.write_text("\n".join(lines), encoding="utf-8")
        print("Report:", report)
        print("\n".join(lines))
    else:
        print("Bye!")


# ---------------------------------------------------------------------------
# Special mini-apps (kind-specific flows) — now with live options
# ---------------------------------------------------------------------------

def special(training) -> bool:
    """Run kind-specific UIs. Return True if this handled the whole run."""
    k = KIND
    if k == "portfolio":
        run_portfolio()
        return True

    if k == "game_gesture":
        print("1) Type your move")
        print("2) Camera: show rock/paper/scissors hand (classifies vs samples)")
        print("3) Quit")
        c = ask("Choose: ")
        if c == "3":
            print("Bye!")
            return True
        if c == "2":
            try:
                path = capture_from_camera("Show hand sign — SPACE=snap")
            except Exception as exc:
                print("Camera failed:", exc)
                return True
            lab, conf, nearest = classify(load_image_features(path), training)
            print("Detected gesture:", lab, f"({conf:.0%}) nearest={nearest}")
            move = lab if lab in LABELS else ask("Could not match. Type rock/paper/scissors: ").lower()
        else:
            move = ask("Your move rock/paper/scissors: ").lower()
        move = {"r": "rock", "p": "paper", "s": "scissors"}.get(move, move)
        if move not in LABELS:
            print("Unknown")
            return True
        ai = random.choice(LABELS)
        print("AI plays:", ai)
        if move == ai:
            print("TIE")
        elif (move, ai) in {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")}:
            print("YOU WIN")
        else:
            print("AI WINS")
        print("Kid meaning: classify gesture, then apply game rules.")
        return True

    if k == "command_sim":
        print("1) Type commands")
        print("2) Speak commands (speech-to-text or type fallback)")
        mode = ask("Choose: ")
        x = y = 2
        dir_i = 0
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        names = list("NESW")
        for step in range(5):
            if mode == "2":
                cmd = speech_to_text(3.0).lower()
            else:
                cmd = ask(f"Step {step+1} command forward/stop/left/right: ").lower()
            if "left" in cmd:
                dir_i = (dir_i - 1) % 4
                action = "left"
            elif "right" in cmd:
                dir_i = (dir_i + 1) % 4
                action = "right"
            elif "forward" in cmd or "go" in cmd:
                dx, dy = dirs[dir_i]
                x = max(0, min(4, x + dx))
                y = max(0, min(4, y + dy))
                action = "forward"
            else:
                action = "stop"
            print(
                f"Car at ({x},{y}) facing {names[dir_i]} | {DEMO_MAP.get(action, action)}"
            )
        print("Kid meaning: commands become robot actions.")
        return True

    if k == "chatbot":
        faq = {
            "timing": "School runs 9:00 AM to 3:30 PM on weekdays.",
            "exam": "Exams are announced two weeks early on the notice board.",
            "holiday": "Next holiday list is with the class teacher.",
            "contact": "Office phone: 000-123-4567 (demo number).",
        }
        print("1) Type question  2) Speak question")
        mode = ask("Choose: ")
        q = speech_to_text(4.0).lower() if mode == "2" else ask(
            "Ask about timing/exam/holiday/contact: "
        ).lower()
        lab = "timing"
        if any(w in q for w in ["exam", "test"]):
            lab = "exam"
        if any(w in q for w in ["holiday", "leave"]):
            lab = "holiday"
        if any(w in q for w in ["contact", "phone", "call"]):
            lab = "contact"
        print("Intent:", lab)
        print("Answer:", faq[lab])
        print("Kid meaning: match intent then reply.")
        return True

    if k == "translate":
        table = {
            "hello": ("hello", "നമസ്കാരം"),
            "thank you": ("thank you", "നന്ദി"),
            "school": ("school", "സ്കൂൾ"),
            "friend": ("friend", "സുഹൃത്ത്"),
            "water": ("water", "വെള്ളം"),
        }
        print("1) Type phrase  2) Speak phrase")
        mode = ask("Choose: ")
        text = speech_to_text(3.0).lower() if mode == "2" else ask(
            "Type hello/thank you/school/friend/water: "
        ).lower()
        key = text if text in table else next((kk for kk in table if kk in text), "")
        if key:
            print("English:", table[key][0])
            print("Malayalam:", table[key][1])
        else:
            print("Unknown phrase in demo dictionary")
        print("Kid meaning: translation maps language patterns.")
        return True

    if k == "qa":
        kb = (
            "Kerala is a state in India known for backwaters and schools. "
            "Artificial intelligence helps computers learn patterns from data. "
            "A model uses features, not human feelings, to make predictions."
        )
        print(kb)
        print("1) Type question  2) Speak question")
        mode = ask("Choose: ")
        q = speech_to_text(4.0).lower() if mode == "2" else ask("Your question: ").lower()
        sents = [s.strip() for s in kb.split(".") if s.strip()]
        best = max(
            sents, key=lambda s: sum(1 for w in q.split() if w and w in s.lower())
        )
        print("Answer:", best)
        print("Kid meaning: retrieve best matching sentence.")
        return True

    if k == "recommend":
        movies = [
            ("Space Penguins", {"space", "fun", "kids"}),
            ("Jungle Robot", {"robot", "adventure", "kids"}),
            ("Mystery Train", {"mystery", "adventure"}),
            ("Ocean Songs", {"music", "ocean", "calm"}),
            ("Code Heroes", {"robot", "school", "fun"}),
        ]
        print("Choices:", ", ".join(m for m, _ in movies))
        liked = [ask("Like 1: "), ask("Like 2: "), ask("Like 3: ")]
        tags = set()
        for name, t in movies:
            if any(
                L and (L.lower() in name.lower() or name.lower() in L.lower())
                for L in liked
            ):
                tags |= t
        if not tags:
            tags = {"fun", "kids"}
        scored = []
        for name, t in movies:
            if any(L and L.lower() in name.lower() for L in liked if L):
                continue
            scored.append((len(tags & t), name))
        scored.sort(reverse=True)
        print("Recommendations:")
        for sc, name in scored[:3]:
            print(f"- {name} (score {sc})")
        print("Kid meaning: similar tags create recommendations.")
        return True

    if k == "summarize":
        print("1) Type / paste text  2) Speak a short paragraph")
        mode = ask("Choose: ")
        text = speech_to_text(8.0) if mode == "2" else ask("Paste one news paragraph: ")
        sents = [
            s.strip()
            for s in text.replace("!", ".").replace("?", ".").split(".")
            if s.strip()
        ]
        if not sents:
            print("No text")
            return True
        freq = {}
        for w in text.lower().split():
            if len(w) > 3:
                freq[w] = freq.get(w, 0) + 1
        ranked = sorted(
            sents,
            key=lambda s: sum(freq.get(w, 0) for w in s.lower().split()),
            reverse=True,
        )
        print("Summary:")
        for i, s in enumerate(ranked[:3], 1):
            print(f"{i}. {s}")
        print("Kid meaning: frequent words help pick key sentences.")
        return True

    if k == "writing":
        print("1) Type sentence  2) Speak sentence")
        mode = ask("Choose: ")
        text = speech_to_text(5.0) if mode == "2" else ask("Type a sentence: ")
        fixes = []
        if text and text[0].islower():
            fixes.append("Start with a capital letter.")
        if text and text[-1] not in ".?!":
            fixes.append("Add ending punctuation.")
        for bad, good in {"teh": "the", "recieve": "receive", "seperate": "separate"}.items():
            if bad in text.lower():
                fixes.append(f"Spelling: {bad} -> {good}")
        if fixes:
            print("Needs fixes:")
            for f in fixes:
                print("-", f)
        else:
            print("Looks good!")
        print("Kid meaning: language tools check patterns.")
        return True

    if k == "assistant":
        print("Wake word demo: start with hey buddy")
        print("1) Type  2) Speak")
        mode = ask("Choose: ")
        line = speech_to_text(4.0).lower() if mode == "2" else ask("> ").lower()
        if not line.startswith("hey buddy"):
            # Allow spoken form without exact wake if they said buddy/time/joke
            if "buddy" in line or line.startswith("hey"):
                pass
            else:
                print("Say: hey buddy ...")
                return True
        cmd = line.replace("hey buddy", "", 1).strip()
        if "time" in cmd:
            print("Time:", datetime.now().strftime("%H:%M"))
        elif "joke" in cmd:
            print("Why did the robot go to school? To improve its data-tude!")
        else:
            print("Try: hey buddy time / hey buddy joke")
        print("Kid meaning: wake word opens command listening.")
        return True

    if k == "notepad":
        print("1) Type spoken-like words  2) Live speech-to-text")
        mode = ask("Choose: ")
        if mode == "2":
            raw = speech_to_text(6.0)
        else:
            raw = ask("Type spoken-like words (use period/comma): ")
        text = raw.replace(" period", ".").replace(" comma", ",")
        if text:
            text = text[0].upper() + text[1:]
        ensure_out()
        path = OUT / "notes.txt"
        with path.open("a", encoding="utf-8") as f:
            f.write(text + "\n")
        print("Saved", path)
        print(text)
        print("Kid meaning: speech-like words become notes.")
        return True

    if k == "dashboard":
        samples = [
            "I love this product",
            "worst quality ever",
            "amazing and great",
            "bad and broken",
            "happy with the item",
            "terrible service",
        ]
        train = [
            ("positive", text_features("love great amazing happy good"), Path("p")),
            ("negative", text_features("bad worst terrible broken hate"), Path("n")),
        ]
        pos = neg = 0
        for s in samples:
            lab, _, _ = classify(text_features(s), train)
            if lab == "positive":
                pos += 1
            else:
                neg += 1
        print("positive |", "#" * pos, pos)
        print("negative |", "#" * neg, neg)
        ensure_out()
        (OUT / "dashboard.txt").write_text(
            f"positive={pos}\nnegative={neg}\n", encoding="utf-8"
        )
        print("Kid meaning: classify text, then chart counts.")
        return True

    if k == "gen_image":
        if Image is None:
            print("Pillow missing — pip install Pillow")
            return True
        prompt = ask("Describe scene (robot tree moon car sun): ").lower()
        img = Image.new("RGB", (256, 256), (20, 20, 40))
        d = ImageDraw.Draw(img)
        if "sun" in prompt or "day" in prompt:
            img.paste((135, 206, 235), [0, 0, 256, 256])
            d = ImageDraw.Draw(img)
            d.ellipse((180, 20, 230, 70), fill=(255, 220, 50))
        if "moon" in prompt or "night" in prompt:
            d.ellipse((180, 20, 230, 70), fill=(230, 230, 250))
        if "tree" in prompt:
            d.rectangle((50, 140, 70, 220), fill=(120, 70, 20))
            d.ellipse((30, 90, 90, 160), fill=(30, 150, 50))
        if "robot" in prompt:
            d.rectangle((140, 120, 200, 200), fill=(160, 160, 180))
        if "car" in prompt:
            d.rectangle((40, 180, 130, 210), fill=(200, 40, 40))
        ensure_out()
        path = OUT / "generated.png"
        img.save(path)
        print("Generated:", path)
        print("Kid meaning: a prompt guides generated shapes.")
        return True

    if k == "prompt_arena":
        print("1) Type prompt  2) Speak prompt")
        mode = ask("Choose: ")
        prompt = speech_to_text(6.0) if mode == "2" else ask("Enter a prompt: ")
        score = 0
        tips = []
        if len(prompt.split()) >= 8:
            score += 1
        else:
            tips.append("Add more detail.")
        if any(w in prompt.lower() for w in ["you are", "act as", "role"]):
            score += 1
        else:
            tips.append("Add a role.")
        if any(w in prompt.lower() for w in ["don't", "do not", "avoid", "without"]):
            score += 1
        else:
            tips.append("Add what to avoid.")
        if any(w in prompt.lower() for w in ["steps", "list", "format", "json", "bullet"]):
            score += 1
        else:
            tips.append("Ask for output format.")
        print("Score:", score, "/ 4 =>", "strong" if score >= 3 else "weak")
        for t in tips:
            print("-", t)
        print("Kid meaning: better prompts give better AI results.")
        return True

    if k == "comic":
        idea = ask("Story idea: ")
        hero = ask("Hero name: ")
        print("Panel 1:", f"{hero} finds a problem about {idea}.")
        print("Panel 2:", f"{hero} tries an AI idea.")
        print("Panel 3:", f"{hero} helps everyone.")
        print("Kid meaning: one idea expands into panels.")
        return True

    if k == "story":
        print("You wake in a school lab. A robot waves.")
        c1 = ask("(a) talk to robot (b) open box: ").lower()
        if c1.startswith("a"):
            c2 = ask("(a) water helper (b) homework helper: ").lower()
            end = (
                "build a clean-water alert"
                if c2.startswith("a")
                else "build a study coach"
            )
        else:
            c2 = ask("(a) follow map (b) call friends: ").lower()
            end = (
                "find a secret eco garden"
                if c2.startswith("a")
                else "solve it as a team"
            )
        print("Ending: you", end)
        print("Kid meaning: branch choices change story paths.")
        return True

    if k == "logo":
        brand = ask("Brand name: ")
        vibe = ask("Vibe eco/fast/fun/smart: ").lower()
        styles = {
            "eco": [f"[~{brand}~]", f"({brand})"],
            "fast": [f">>{brand}", f"{brand}>>"],
            "fun": [f"*{brand}*", f"^{brand}^"],
            "smart": [f"[#{brand}]", f"AI:{brand}"],
        }
        for i, o in enumerate(styles.get(vibe, styles["smart"]), 1):
            print(i, o)
        print("Kid meaning: style words create design variations.")
        return True

    if k == "persona_chat":
        who = ask("Persona gandhi/lincoln/tesla: ").lower()
        if who not in LABELS:
            who = LABELS[0] if LABELS else "gandhi"
        print("1) Type question  2) Speak question")
        mode = ask("Choose: ")
        q = speech_to_text(5.0) if mode == "2" else ask("Your question: ")
        style = {
            "gandhi": "with peace and simple living",
            "lincoln": "with honesty and careful words",
            "tesla": "with invention and electricity curiosity",
        }.get(who, "with kindness")
        print(
            f"{who.title()}: Let us think {style} about '{q}'. Learning and service matter most."
        )
        print("Kid meaning: persona prompts change reply style.")
        return True

    if k == "music_gen":
        mood = ask("Mood happy/calm/thrilling: ").lower()
        if mood not in LABELS:
            mood = LABELS[0] if LABELS else "happy"
        scale = {
            "happy": ["C", "D", "E", "G", "A"],
            "calm": ["C", "E", "F", "A"],
            "thrilling": ["D", "F", "G", "B"],
        }.get(mood, ["C", "E", "G"])
        notes = [random.choice(scale) for _ in range(8)]
        print("Melody:", " - ".join(notes))
        ensure_out()
        (OUT / "melody.txt").write_text(" ".join(notes), encoding="utf-8")
        print("Kid meaning: mood rules choose note patterns.")
        return True

    if k == "codegen":
        idea = ask("Tiny game idea: ")
        code = (
            f"# Starter for: {idea}\n"
            "print('Welcome')\n"
            "score = 0\n"
            "if input('Type go: ').lower() == 'go':\n"
            "    score += 1\n"
            "print('Score', score)\n"
        )
        ensure_out()
        path = OUT / "starter_game.py"
        path.write_text(code, encoding="utf-8")
        print(code)
        print("Saved", path)
        print("Kid meaning: plain words can draft starter code.")
        return True

    if k == "tutor":
        print("1) Type homework question  2) Speak question")
        mode = ask("Choose: ")
        q = speech_to_text(5.0) if mode == "2" else ask("Homework question: ")
        print("Step 1: Read carefully ->", q)
        print("Step 2: Mark numbers and key words.")
        print("Step 3: Choose a method.")
        print("Step 4: Solve slowly.")
        print("Step 5: Check if the answer makes sense.")
        print("Guardrail: ask a teacher if still stuck.")
        print("Kid meaning: tutors teach steps with safety guardrails.")
        return True

    if k == "rl_grid":
        grid = [list("S..."), list(".X.."), list("..X."), list("...G")]
        x = y = 0
        path = [(0, 0)]
        for _ in range(20):
            if grid[y][x] == "G":
                break
            options = []
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < 4 and 0 <= ny < 4 and grid[ny][nx] != "X":
                    options.append((abs(3 - nx) + abs(3 - ny), nx, ny))
            if not options:
                break
            options.sort()
            _, x, y = options[0]
            path.append((x, y))
        print("Path:", path)
        for row in grid:
            print("".join(row))
        print("Kid meaning: agent prefers moves closer to goal and avoids obstacles.")
        return True

    if k == "smart_home":
        occ = ask("Anyone home? yes/no: ").lower() in {"yes", "y"}
        temp = float(ask("Outdoor temp C: ") or "30")
        day = ask("Daylight? yes/no: ").lower() in {"yes", "y"}
        lights = "OFF" if day or not occ else "ON"
        ac = "OFF eco" if not occ else ("ON cool" if temp >= 28 else "OFF")
        print("Lights:", lights)
        print("AC:", ac)
        print("Kid meaning: sensors + rules make eco automation.")
        return True

    if k == "multi_agent":
        ns = int(ask("Cars North-South 0-10: ") or "3")
        ew = int(ask("Cars East-West 0-10: ") or "5")
        plan = (
            "NS green longer"
            if ns > ew
            else ("EW green longer" if ew > ns else "Equal turns")
        )
        print("Agents agree:", plan)
        print("Kid meaning: multi-agent systems coordinate.")
        return True

    if k == "health":
        print("Educational only. Not medical advice.")
        print("1) Type symptoms  2) Speak symptoms")
        mode = ask("Choose: ")
        text = speech_to_text(5.0).lower() if mode == "2" else ask("Symptoms: ").lower()
        lab = "unknown"
        if any(w in text for w in ["sneeze", "cough", "cold", "fever"]):
            lab = "cold"
        if any(w in text for w in ["itchy", "pollen", "allergy"]):
            lab = "allergy"
        if any(w in text for w in ["stomach", "vomit", "nausea"]):
            lab = "stomach"
        if any(w in text for w in ["rash", "skin"]):
            lab = "skin"
        print("Category:", DEMO_MAP.get(lab, lab))
        print("Please see a doctor for real care.")
        print("Kid meaning: models map text to rough categories, never replace doctors.")
        return True

    if k == "budget":
        spends = []
        for i in range(5):
            cat = ask(f"Spend {i+1} category: ").lower() or "other"
            amt = float(ask("Amount: ") or "0")
            spends.append((cat, amt))
        total = sum(a for _, a in spends)
        by = {}
        for c, a in spends:
            by[c] = by.get(c, 0) + a
        print("Total:", total)
        for c, a in sorted(by.items(), key=lambda x: -x[1]):
            print(f"- {c}: {a}")
        top = max(by, key=by.get) if by else "other"
        print("Tip: reduce", top, "and save", round(total * 0.1, 2))
        print("Kid meaning: spending patterns create smart tips.")
        return True

    if k == "capstone_setup":
        problem = ask("School/village problem: ")
        users = ask("Who is helped: ")
        data = ask("What data/signals: ")
        model = ask("AI idea vision/nlp/rules: ")
        plan = (
            "MEGA AI APP PLAN\n"
            f"Problem: {problem}\n"
            f"Users: {users}\n"
            f"Data: {data}\n"
            f"AI idea: {model}\n"
            "MVP: input -> AI prediction -> result -> history\n"
            "Next: prototype and test with 3 friends.\n"
        )
        ensure_out()
        path = OUT / "mega_plan.txt"
        path.write_text(plan, encoding="utf-8")
        print(plan)
        print("Saved", path)
        print("Kid meaning: great AI apps start with a clear plan.")
        return True

    if k == "capstone_polish":
        items = [
            "App runs without crash",
            "README explains usage",
            "Sample data included",
            "Privacy warning added",
            "Demo script practiced",
        ]
        st = {}
        for i, it in enumerate(items, 1):
            st[it] = ask(f"{i}) {it} done? yes/no: ").lower() in {"yes", "y"}
        ensure_out()
        path = OUT / "polish_checklist.json"
        path.write_text(json.dumps(st, indent=2), encoding="utf-8")
        print("Ready score:", sum(1 for v in st.values() if v), "/", len(items))
        print("Saved", path)
        print("Kid meaning: polish makes projects presentation-ready.")
        return True

    if k == "auth_voice":
        print("Demo owner passphrase: open sesame")
        print("1) Type passphrase + style")
        print("2) Live mic: record voice fingerprint + type passphrase")
        print("3) Speak passphrase (speech-to-text) + mic fingerprint")
        mode = ask("Choose: ")
        if mode == "2":
            try:
                wav = record_microphone(2.5)
                feats = load_audio_features(wav)
                # Owner style heuristic: mid energy + mid zcr ≈ style 2
                style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)
                style_score = max(1, min(3, style_score))
                print("Voice style estimate from mic:", style_score)
                said = ask("Passphrase (type): ").lower()
                style = str(style_score)
            except Exception as exc:
                print("Mic failed:", exc)
                said = ask("Passphrase: ").lower()
                style = ask("Voice style number 1-3 (owner=2): ")
        elif mode == "3":
            said = speech_to_text(3.0).lower()
            try:
                wav = record_microphone(2.0)
                feats = load_audio_features(wav)
                style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)
                style = str(max(1, min(3, style_score)))
                print("Voice style estimate:", style)
            except Exception:
                style = ask("Voice style number 1-3 (owner=2): ")
        else:
            said = ask("Passphrase: ").lower()
            style = ask("Voice style number 1-3 (owner=2): ")
        print("UNLOCKED" if said == "open sesame" and style == "2" else "LOCKED")
        print("Kid meaning: secret words + voice fingerprint style unlock access.")
        return True

    if k == "vision_overlay":
        print("1) Demo sample  2) Camera live  3) File path")
        c = ask("Choose: ")
        path = None
        if c == "2":
            try:
                path = capture_from_camera("Face the camera — SPACE=snap")
            except Exception as exc:
                print("Camera failed:", exc)
                return True
            feats = load_image_features(path)
        elif c == "3":
            path = Path(ask("Path: ")).expanduser()
            if not path.exists():
                print("File not found")
                return True
            feats = load_image_features(path)
        else:
            item = pick_sample(training)
            if not item:
                return True
            _, feats, path = item
        print("Using", path.name if path else "?")
        print("Eye-line estimate y=", round(0.35 + feats.get("mean", 0) * 0.05, 3))
        if Image is not None and path is not None and path.exists():
            img = Image.open(path).convert("RGB").resize((128, 128))
            d = ImageDraw.Draw(img)
            d.rectangle((30, 40, 55, 55), outline=(20, 20, 200), width=2)
            d.rectangle((73, 40, 98, 55), outline=(20, 20, 200), width=2)
            d.line((55, 48, 73, 48), fill=(20, 20, 200), width=2)
            ensure_out()
            outp = OUT / "glasses_preview.png"
            img.save(outp)
            print("Preview:", outp)
        print("Kid meaning: face points help place AR glasses.")
        return True

    if k == "vision_count":
        print("1) Count demo samples  2) Live camera snap (counts as +1 item)")
        c = ask("Choose: ")
        if c == "2":
            try:
                path = capture_from_camera("Hold item in green box — SPACE=snap")
                print("Detected item frame:", path.name)
                print("Total live detections this run: 1")
                print("(In factories, each frame crossing a line adds one.)")
            except Exception as exc:
                print("Camera failed:", exc)
            return True
        for i, (_, _, path) in enumerate(training, 1):
            print("Item", i, path.name)
        print("Total:", len(training))
        print("Kid meaning: each detection adds one to the counter.")
        return True

    if k == "vision_motion":
        print("1) Compare two demo samples  2) Live: two camera snaps")
        c = ask("Choose: ")
        if c == "2":
            try:
                print("Snap 1 — empty / still scene")
                p1 = capture_from_camera("STILL scene — SPACE=snap")
                print("Snap 2 — move or add object")
                p2 = capture_from_camera("MOTION scene — SPACE=snap")
                d = feat_dist(load_image_features(p1), load_image_features(p2))
                lab = "motion" if d > 0.05 else "still"
                print("Difference:", round(d, 4))
                print("Result:", DEMO_MAP.get(lab, lab))
            except Exception as exc:
                print("Camera failed:", exc)
            print("Kid meaning: large frame differences mean motion.")
            return True
        if len(training) < 2:
            print("Need at least 2 samples")
            return True
        d = feat_dist(training[0][1], training[1][1])
        lab = "motion" if d > 0.05 else "still"
        print("Difference:", round(d, 4))
        print("Result:", DEMO_MAP.get(lab, lab))
        print("Kid meaning: large frame differences mean motion.")
        return True

    if k == "vision_measure":
        print("1) Demo sample  2) Camera live  3) File path")
        c = ask("Choose: ")
        if c == "2":
            try:
                path = capture_from_camera("Stand in frame — SPACE=snap")
                feats = load_image_features(path)
            except Exception as exc:
                print("Camera failed:", exc)
                return True
        elif c == "3":
            path = Path(ask("Path: ")).expanduser()
            if not path.exists():
                print("Missing file")
                return True
            feats = load_image_features(path)
        else:
            item = pick_sample(training)
            if not item:
                return True
            _, feats, path = item
        height = round(120 + feats.get("edge", 0) * 80, 1)
        arm = round(height * 0.98, 1)
        print("Image:", path.name if path else "?")
        print("Relative height units:", height)
        print("Relative arm span units:", arm)
        print("Kid meaning: body boxes become measurements with calibration.")
        return True

    if k == "music_gesture":
        print("1) Type hand zone 1-5  2) Camera: map brightness band to zone")
        c = ask("Choose: ")
        if c == "2":
            try:
                path = capture_from_camera("Move hand left/right — SPACE=snap")
                feats = load_image_features(path)
                # Map mean brightness / edge into zone 1-5
                zone_n = 1 + int(min(4, max(0, feats.get("mean", 0.5) * 5)))
                zone = str(zone_n)
                print("Estimated zone from image:", zone)
            except Exception as exc:
                print("Camera failed:", exc)
                zone = ask("Hand zone 1-5: ")
        else:
            zone = ask("Hand zone 1-5: ")
        notes = {"1": "C", "2": "D", "3": "E", "4": "F", "5": "G"}
        print("Playing:", notes.get(zone, "C"))
        print("Kid meaning: gesture zones map to notes.")
        return True

    if k in ("vision_match", "vision_match_db"):
        print("1) Demo sample  2) Camera live  3) File path")
        c = ask("Choose: ")
        if c == "2":
            try:
                path = capture_from_camera("Face camera — SPACE=snap")
                feats = load_image_features(path)
            except Exception as exc:
                print("Camera failed:", exc)
                return True
        elif c == "3":
            path = Path(ask("Path: ")).expanduser()
            if not path.exists():
                print("Missing file")
                return True
            feats = load_image_features(path)
        else:
            item = pick_sample(training)
            if not item:
                return True
            _, feats, path = item
        lab, conf, nearest = classify(feats, training)
        print("Image:", path.name if path else "?")
        print("Match:", lab, f"({conf:.0%})")
        print("Nearest:", nearest)
        if k == "vision_match_db":
            ensure_out()
            att = OUT / "attendance.csv"
            new = not att.exists()
            with att.open("a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["name", "status"])
                w.writerow([lab, "present"])
            print("Attendance:", att)
        print("Kid meaning: feature vectors match identities in a tiny database.")
        return True

    return False


# ---------------------------------------------------------------------------
# Main menu — demo + file + live camera + live mic
# ---------------------------------------------------------------------------

def main():
    print(TITLE)
    print("Concept:", CONCEPT)
    print_live_status()
    training = collect_training()
    print("Training items:", len(training))

    # Kind-specific apps (may include their own live sub-menus)
    if special(training):
        return

    # Generic classifier apps
    print("")
    print("1) Demo sample")
    print("2) File path or typed text")
    if KIND in VISION_KINDS or KIND.startswith("vision") or KIND.startswith("tf_"):
        print("3) Camera live (webcam snap)")
    else:
        print("3) Camera live (optional — for image projects)")
    if KIND in AUDIO_KINDS or KIND in SPEECH_TEXT_KINDS or KIND == "text_class":
        print("4) Mic live (record / speech)")
    else:
        print("4) Mic live (optional — for audio/voice projects)")
    print("5) Quit")
    c = ask("Choose: ")
    if c == "5":
        print("Bye!")
        return

    source = "demo"
    features = None
    path = None

    text_kinds = {
        "text_class",
        "dashboard",
        "assistant",
        "writing",
        "chatbot",
        "translate",
        "qa",
        "tutor",
        "prompt_arena",
    }

    if c == "3":
        # Live camera path
        try:
            path = capture_from_camera()
            source = str(path)
            features = load_image_features(path)
            classify_path_or_features(path, features, training, source)
        except Exception as exc:
            print("Camera failed:", exc)
            again = ask("Try demo mode instead? yes/no: ").lower()
            if again in {"yes", "y"}:
                item = pick_sample(training)
                if not item:
                    return
                _, features, path = item
                classify_path_or_features(path, features, training, str(path))
        return

    if c == "4":
        # Live mic / speech path
        if KIND in SPEECH_TEXT_KINDS or KIND == "text_class":
            text = speech_to_text(4.0)
            features = text_features(text)
            source = "live_speech:" + text[:40]
            for L in LABELS:
                if L.replace("_", " ") in text.lower() or L in text.lower():
                    print_result(source, L, 0.9, "keyword", features)
                    return
            lab, conf, nearest = classify(
                features,
                training or [(L, text_features(L), Path(L)) for L in LABELS],
            )
            print_result(source, lab, conf, nearest, features)
            return
        # Pure audio fingerprint projects
        try:
            path = record_microphone(3.0)
            source = str(path)
            features = load_audio_features(path)
            classify_path_or_features(path, features, training, source)
        except Exception as exc:
            print("Mic failed:", exc)
            again = ask("Use a demo sample instead? yes/no: ").lower()
            if again in {"yes", "y"}:
                item = pick_sample(training)
                if item:
                    _, features, path = item
                    classify_path_or_features(path, features, training, str(path))
        return

    if c == "2" and KIND in text_kinds:
        text = ask("Type text: ")
        features = text_features(text)
        source = "typed_text"
        for L in LABELS:
            if L.replace("_", " ") in text.lower() or L in text.lower():
                print_result(source, L, 0.9, "keyword", features)
                return
        lab, conf, nearest = classify(
            features,
            training or [(L, text_features(L), Path(L)) for L in LABELS],
        )
        print_result(source, lab, conf, nearest, features)
        return

    if c == "2":
        path = Path(ask("Path: ")).expanduser()
        if not path.exists():
            text = ask("File missing. Type a label/description instead: ")
            for L in LABELS:
                if L in text.lower():
                    print_result("typed", L, 0.9, "keyword", text_features(text))
                    return
            features = text_features(text)
            lab, conf, nearest = classify(features, training)
            print_result("typed", lab, conf, nearest, features)
            return
        source = str(path)
        classify_path_or_features(path, None, training, source)
        return

    # Default: demo sample
    item = pick_sample(training)
    if not item:
        return
    _, features, path = item
    classify_path_or_features(path, features, training, str(path))


if __name__ == "__main__":
    main()
