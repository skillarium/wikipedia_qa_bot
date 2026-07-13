# Line-by-line (English + Malayalam)

This file combines both languages for bilingual classrooms.

---

## English

# Line-by-line guide: main.py

**Project:** Wikipedia QA Bot

**Audience:** Students & teachers (beginner Python)

Every line of `main.py` is listed below with a plain-English explanation of what it does. Live modes (camera / mic / speech) are included in this version.

---

### Line 1
```text
#!/usr/bin/env python3
```
**What it does:** Shebang: on Mac/Linux this tells the OS to run the file with Python 3.

### Line 2
```text
"""Shared beginner AI project engine (v2 — demo + live camera/mic).
```
**What it does:** Start of a documentation string (explains the file or function).

### Line 3
```text
 
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 4
```text
Reads meta.json in the same folder to configure each project.
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 5
```text
Supports:
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 6
```text
  - Demo samples (built-in images / audio / text)
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 7
```text
  - File path or typed text
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 8
```text
  - Live camera (OpenCV) for vision projects
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 9
```text
  - Live microphone (sounddevice) for audio/voice projects
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 10
```text
  - Optional speech-to-text (SpeechRecognition) for voice-text projects
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 11
```text
 
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 12
```text
Missing hardware/packages never crash the program: you get a clear message
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 13
```text
and can fall back to demo or typed input.
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 14
```text
"""
```
**What it does:** End of the documentation string.

### Line 15
```text
from __future__ import annotations
```
**What it does:** Enable modern type-hint syntax on older Python versions.

### Line 16
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 17
```text
# --- Standard library (always available with Python) ---
```
**What it does:** Comment for humans: --- Standard library (always available with Python) ---

### Line 18
```text
import csv          # write simple result tables
```
**What it does:** Save prediction rows into simple spreadsheet-style CSV files.

### Line 19
```text
import json         # read meta.json and save portfolio state
```
**What it does:** Read project settings (meta.json) and save checklist state as JSON.

### Line 20
```text
import math         # distance math for nearest-neighbor classify
```
**What it does:** Do distance math (square root) for nearest-neighbor classification.

### Line 21
```text
import random       # AI rock-paper-scissors and tiny-net weights
```
**What it does:** Pick random AI moves and tiny-network weights for teaching demos.

### Line 22
```text
import struct       # unpack raw WAV sample bytes
```
**What it does:** Unpack raw binary WAV samples into Python integers.

### Line 23
```text
import sys          # exit codes / version checks if needed
```
**What it does:** Talk to the Python runtime (paths, versions) if needed.

### Line 24
```text
import time         # short delays for camera preview
```
**What it does:** Wait a moment for camera warm-up or auto-capture timeouts.

### Line 25
```text
import wave         # read/write WAV audio files
```
**What it does:** Read and write standard .wav microphone/sample audio files.

### Line 26
```text
from datetime import datetime  # timestamps on reports
```
**What it does:** Stamp portfolio reports with the current date and time.

### Line 27
```text
from pathlib import Path       # safe file paths on Windows/Mac/Linux
```
**What it does:** Build safe file paths that work on Windows, Mac, and Linux.

### Line 28
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 29
```text
# --- Project folder layout ---
```
**What it does:** Comment for humans: --- Project folder layout ---

### Line 30
```text
ROOT = Path(__file__).resolve().parent          # this project's folder
```
**What it does:** Absolute path to this project folder.

### Line 31
```text
SAMPLE = ROOT / "sample_data"                   # demo images / wav / text
```
**What it does:** Folder holding demo images, audio, and text samples.

### Line 32
```text
OUT = ROOT / "output"                           # results, captures, reports
```
**What it does:** Folder where results, camera snaps, and mic clips are saved.

### Line 33
```text
CAMERA_CAPTURE = OUT / "camera_capture.png"     # last webcam still
```
**What it does:** Default filename for the last webcam photo.

### Line 34
```text
MIC_CAPTURE = OUT / "mic_capture.wav"           # last microphone clip
```
**What it does:** Default filename for the last microphone recording.

### Line 35
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 36
```text
# --- Load per-project settings from meta.json ---
```
**What it does:** Comment for humans: --- Load per-project settings from meta.json ---

### Line 37
```text
META = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
```
**What it does:** Dictionary loaded from meta.json (title, kind, labels...).

### Line 38
```text
LABELS = META.get("labels", [])                 # class names, e.g. happy/sad
```
**What it does:** List of class names this project can predict.

### Line 39
```text
DEMO_MAP = META.get("demo_map", {})             # kid-friendly label meanings
```
**What it does:** Kid-friendly meanings for each label.

### Line 40
```text
KIND = META.get("kind", "vision_class")         # which mini-app behavior
```
**What it does:** Which mini-app behavior to run (vision, audio, chatbot...).

### Line 41
```text
TITLE = META.get("title", "AI Project")
```
**What it does:** Human-readable project title shown at startup.

### Line 42
```text
SUMMARY = META.get("summary", "Beginner AI teaching demo.")
```
**What it does:** One-line kid meaning printed after a result.

### Line 43
```text
CONCEPT = META.get("concept", "AI basics")
```
**What it does:** Short concept phrase for the project theme.

### Line 44
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 45
```text
# --- Optional third-party packages (soft imports) ---
```
**What it does:** Comment for humans: --- Optional third-party packages (soft imports) ---

### Line 46
```text
try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 47
```text
    from PIL import Image, ImageDraw  # image load / simple drawing
```
**What it does:** Open images, resize them, and draw simple overlays (Pillow).

### Line 48
```text
except ImportError:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 49
```text
    Image = None
```
**What it does:** Program statement: `Image = None`

### Line 50
```text
    ImageDraw = None
```
**What it does:** Program statement: `ImageDraw = None`

### Line 51
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 52
```text
try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 53
```text
    import cv2  # OpenCV — real webcam
```
**What it does:** OpenCV library: open the webcam and grab live frames.

### Line 54
```text
except ImportError:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 55
```text
    cv2 = None
```
**What it does:** Store a value in a variable for later use. `cv2 = None`

### Line 56
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 57
```text
try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 58
```text
    import numpy as np  # arrays for mic samples and camera conversion
```
**What it does:** Fast numeric arrays for audio samples and image conversion.

### Line 59
```text
except ImportError:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 60
```text
    np = None
```
**What it does:** Store a value in a variable for later use. `np = None`

### Line 61
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 62
```text
try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 63
```text
    import sounddevice as sd  # live microphone recording
```
**What it does:** Record live audio from the computer microphone.

### Line 64
```text
except ImportError:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 65
```text
    sd = None
```
**What it does:** Store a value in a variable for later use. `sd = None`

### Line 66
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 67
```text
try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 68
```text
    import speech_recognition as sr  # optional speech → text
```
**What it does:** Turn spoken words into text (speech-to-text).

### Line 69
```text
except ImportError:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 70
```text
    sr = None
```
**What it does:** Store a value in a variable for later use. `sr = None`

### Line 71
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 72
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 73
```text
# Kinds that benefit from a live webcam still photo
```
**What it does:** Comment for humans: Kinds that benefit from a live webcam still photo

### Line 74
```text
VISION_KINDS = {
```
**What it does:** Set of project kinds that offer Camera live mode.

### Line 75
```text
    "vision_class",
```
**What it does:** Program statement: `"vision_class",`

### Line 76
```text
    "vision_gesture",
```
**What it does:** Program statement: `"vision_gesture",`

### Line 77
```text
    "vision_overlay",
```
**What it does:** Program statement: `"vision_overlay",`

### Line 78
```text
    "vision_count",
```
**What it does:** Program statement: `"vision_count",`

### Line 79
```text
    "vision_motion",
```
**What it does:** Program statement: `"vision_motion",`

### Line 80
```text
    "vision_measure",
```
**What it does:** Program statement: `"vision_measure",`

### Line 81
```text
    "vision_match",
```
**What it does:** Program statement: `"vision_match",`

### Line 82
```text
    "vision_match_db",
```
**What it does:** Program statement: `"vision_match_db",`

### Line 83
```text
    "tf_emotion",
```
**What it does:** Program statement: `"tf_emotion",`

### Line 84
```text
    "tf_sketch",
```
**What it does:** Program statement: `"tf_sketch",`

### Line 85
```text
    "music_gesture",
```
**What it does:** Program statement: `"music_gesture",`

### Line 86
```text
    "game_gesture",
```
**What it does:** Program statement: `"game_gesture",`

### Line 87
```text
}
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 88
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 89
```text
# Kinds that benefit from a live microphone clip
```
**What it does:** Comment for humans: Kinds that benefit from a live microphone clip

### Line 90
```text
AUDIO_KINDS = {
```
**What it does:** Set of project kinds that offer Mic record mode.

### Line 91
```text
    "audio_class",
```
**What it does:** Program statement: `"audio_class",`

### Line 92
```text
    "auth_voice",
```
**What it does:** Program statement: `"auth_voice",`

### Line 93
```text
}
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 94
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 95
```text
# Kinds that want spoken words turned into text (or typed fallback)
```
**What it does:** Comment for humans: Kinds that want spoken words turned into text (or typed fallback)

### Line 96
```text
SPEECH_TEXT_KINDS = {
```
**What it does:** Kinds that prefer speech-to-text (with type fallback).

### Line 97
```text
    "assistant",
```
**What it does:** Program statement: `"assistant",`

### Line 98
```text
    "translate",
```
**What it does:** Program statement: `"translate",`

### Line 99
```text
    "notepad",
```
**What it does:** Program statement: `"notepad",`

### Line 100
```text
    "command_sim",
```
**What it does:** Program statement: `"command_sim",`

### Line 101
```text
    "chatbot",
```
**What it does:** Program statement: `"chatbot",`

### Line 102
```text
    "qa",
```
**What it does:** Program statement: `"qa",`

### Line 103
```text
    "writing",
```
**What it does:** Program statement: `"writing",`

### Line 104
```text
    "text_class",
```
**What it does:** Program statement: `"text_class",`

### Line 105
```text
    "persona_chat",
```
**What it does:** Program statement: `"persona_chat",`

### Line 106
```text
    "tutor",
```
**What it does:** Program statement: `"tutor",`

### Line 107
```text
    "prompt_arena",
```
**What it does:** Program statement: `"prompt_arena",`

### Line 108
```text
    "health",
```
**What it does:** Program statement: `"health",`

### Line 109
```text
    "summarize",
```
**What it does:** Program statement: `"summarize",`

### Line 110
```text
}
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 111
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 112
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 113
```text
def ask(prompt: str) -> str:
```
**What it does:** Read one line of keyboard input and strip spaces.

### Line 114
```text
    """Read one line from the keyboard (stripped of spaces)."""
```
**What it does:** One-line documentation string for the next code block.

### Line 115
```text
    return input(prompt).strip()
```
**What it does:** Exit this function and send a value back to the caller. `return input(prompt).strip()`

### Line 116
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 117
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 118
```text
def ensure_out() -> None:
```
**What it does:** Create the output/ folder so saves never fail for a missing directory.

### Line 119
```text
    """Create the output folder if it does not exist yet."""
```
**What it does:** One-line documentation string for the next code block.

### Line 120
```text
    OUT.mkdir(parents=True, exist_ok=True)
```
**What it does:** Step inside `ensure_out()`: `OUT.mkdir(parents=True, exist_ok=True)`

### Line 121
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 122
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 123
```text
def package_status() -> dict[str, bool]:
```
**What it does:** Check which optional live packages are installed.

### Line 124
```text
    """Report which optional live packages are installed."""
```
**What it does:** One-line documentation string for the next code block.

### Line 125
```text
    return {
```
**What it does:** Exit this function and send a value back to the caller. `return {`

### Line 126
```text
        "Pillow": Image is not None,
```
**What it does:** Step inside `package_status()`: `"Pillow": Image is not None,`

### Line 127
```text
        "OpenCV (camera)": cv2 is not None,
```
**What it does:** Step inside `package_status()`: `"OpenCV (camera)": cv2 is not None,`

### Line 128
```text
        "NumPy": np is not None,
```
**What it does:** Step inside `package_status()`: `"NumPy": np is not None,`

### Line 129
```text
        "sounddevice (mic)": sd is not None,
```
**What it does:** Step inside `package_status()`: `"sounddevice (mic)": sd is not None,`

### Line 130
```text
        "SpeechRecognition": sr is not None,
```
**What it does:** Step inside `package_status()`: `"SpeechRecognition": sr is not None,`

### Line 131
```text
    }
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 132
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 133
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 134
```text
def print_live_status() -> None:
```
**What it does:** Print a student-friendly checklist of live tools (camera/mic).

### Line 135
```text
    """Show students which live tools are ready."""
```
**What it does:** One-line documentation string for the next code block.

### Line 136
```text
    print("Live tools:")
```
**What it does:** Show a message on the screen for the student. `print("Live tools:")`

### Line 137
```text
    for name, ok in package_status().items():
```
**What it does:** Loop: repeat the indented block for each item. `for name, ok in package_status().items():`

### Line 138
```text
        print(f"  [{'OK' if ok else '--'}] {name}")
```
**What it does:** Show a message on the screen for the student. `print(f"  [{'OK' if ok else '--'}] {name}")`

### Line 139
```text
    if cv2 is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if cv2 is None:`

### Line 140
```text
        print("  Tip: pip install opencv-python   → enables Camera mode")
```
**What it does:** Show a message on the screen for the student. `print("  Tip: pip install opencv-python   → enables Camera mode")`

### Line 141
```text
    if sd is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if sd is None:`

### Line 142
```text
        print("  Tip: pip install sounddevice numpy → enables Mic record")
```
**What it does:** Show a message on the screen for the student. `print("  Tip: pip install sounddevice numpy → enables Mic record")`

### Line 143
```text
    if sr is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if sr is None:`

### Line 144
```text
        print("  Tip: pip install SpeechRecognition → enables Speech-to-text")
```
**What it does:** Show a message on the screen for the student. `print("  Tip: pip install SpeechRecognition → enables Speech-to-text")`

### Line 145
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 146
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 147
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 148
```text
# Feature extractors (image / audio / text → small number dictionaries)
```
**What it does:** Comment for humans: Feature extractors (image / audio / text → small number dictionaries)

### Line 149
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 150
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 151
```text
def load_image_features(path: Path) -> dict:
```
**What it does:** Convert a picture into numbers (color, brightness, edges).

### Line 152
```text
    """Turn an image file into simple color/brightness/edge features."""
```
**What it does:** One-line documentation string for the next code block.

### Line 153
```text
    if Image is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if Image is None:`

### Line 154
```text
        # Fallback when Pillow is missing: fake numbers from the file name
```
**What it does:** Comment for humans: Fallback when Pillow is missing: fake numbers from the file name

### Line 155
```text
        seed = sum(path.name.encode()) % 100 / 100.0
```
**What it does:** Store a value in a variable for later use. `seed = sum(path.name.encode()) % 100 / 100.0`

### Line 156
```text
        return {"mean": seed, "r": seed, "g": seed * 0.8, "b": seed * 0.6, "edge": seed * 0.2}
```
**What it does:** Exit this function and send a value back to the caller. `return {"mean": seed, "r": seed, "g": seed * 0.8, "b": seed * 0.6, "edge": seed * 0.2}`

### Line 157
```text
    img = Image.open(path).convert("RGB").resize((32, 32))
```
**What it does:** Store a value in a variable for later use. `img = Image.open(path).convert("RGB").resize((32, 32))`

### Line 158
```text
    px = list(img.getdata())
```
**What it does:** Store a value in a variable for later use. `px = list(img.getdata())`

### Line 159
```text
    n = max(1, len(px))
```
**What it does:** Store a value in a variable for later use. `n = max(1, len(px))`

### Line 160
```text
    r = sum(p[0] for p in px) / n / 255.0
```
**What it does:** Store a value in a variable for later use. `r = sum(p[0] for p in px) / n / 255.0`

### Line 161
```text
    g = sum(p[1] for p in px) / n / 255.0
```
**What it does:** Store a value in a variable for later use. `g = sum(p[1] for p in px) / n / 255.0`

### Line 162
```text
    b = sum(p[2] for p in px) / n / 255.0
```
**What it does:** Store a value in a variable for later use. `b = sum(p[2] for p in px) / n / 255.0`

### Line 163
```text
    gray = [(p[0] + p[1] + p[2]) / 3 / 255.0 for p in px]
```
**What it does:** Store a value in a variable for later use. `gray = [(p[0] + p[1] + p[2]) / 3 / 255.0 for p in px]`

### Line 164
```text
    mean = sum(gray) / n
```
**What it does:** Store a value in a variable for later use. `mean = sum(gray) / n`

### Line 165
```text
    edge = sum(abs(gray[i] - gray[i - 1]) for i in range(1, n)) / n
```
**What it does:** Store a value in a variable for later use. `edge = sum(abs(gray[i] - gray[i - 1]) for i in range(1, n)) / n`

### Line 166
```text
    return {"mean": mean, "r": r, "g": g, "b": b, "edge": edge}
```
**What it does:** Exit this function and send a value back to the caller. `return {"mean": mean, "r": r, "g": g, "b": b, "edge": edge}`

### Line 167
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 168
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 169
```text
def load_audio_features(path: Path) -> dict:
```
**What it does:** Convert a WAV clip into loudness and rhythm-style numbers.

### Line 170
```text
    """Turn a WAV file into loudness / zero-crossing / band features."""
```
**What it does:** One-line documentation string for the next code block.

### Line 171
```text
    try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 172
```text
        with wave.open(str(path), "rb") as w:
```
**What it does:** Open a resource (file/mic) safely and close it automatically. `with wave.open(str(path), "rb") as w:`

### Line 173
```text
            frames = w.readframes(w.getnframes())
```
**What it does:** Store a value in a variable for later use. `frames = w.readframes(w.getnframes())`

### Line 174
```text
            n = len(frames) // 2
```
**What it does:** Store a value in a variable for later use. `n = len(frames) // 2`

### Line 175
```text
            if n <= 0:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if n <= 0:`

### Line 176
```text
                return {"mean": 0.0, "zcr": 0.0, "low": 0.0, "high": 0.0}
```
**What it does:** Exit this function and send a value back to the caller. `return {"mean": 0.0, "zcr": 0.0, "low": 0.0, "high": 0.0}`

### Line 177
```text
            samples = struct.unpack("<" + "h" * n, frames)
```
**What it does:** Store a value in a variable for later use. `samples = struct.unpack("<" + "h" * n, frames)`

### Line 178
```text
            vals = [abs(s) / 32768.0 for s in samples] or [0.0]
```
**What it does:** Store a value in a variable for later use. `vals = [abs(s) / 32768.0 for s in samples] or [0.0]`

### Line 179
```text
            mean = sum(vals) / len(vals)
```
**What it does:** Store a value in a variable for later use. `mean = sum(vals) / len(vals)`

### Line 180
```text
            zc = sum(
```
**What it does:** Store a value in a variable for later use. `zc = sum(`

### Line 181
```text
                1
```
**What it does:** Step inside `load_audio_features()`: `1`

### Line 182
```text
                for i in range(1, len(samples))
```
**What it does:** Loop: repeat the indented block for each item. `for i in range(1, len(samples))`

### Line 183
```text
                if (samples[i - 1] >= 0) != (samples[i] >= 0)
```
**What it does:** Decision: run the next indented block only when this condition is true. `if (samples[i - 1] >= 0) != (samples[i] >= 0)`

### Line 184
```text
            )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 185
```text
            zcr = zc / max(1, len(samples))
```
**What it does:** Store a value in a variable for later use. `zcr = zc / max(1, len(samples))`

### Line 186
```text
            half = max(1, len(vals) // 2)
```
**What it does:** Store a value in a variable for later use. `half = max(1, len(vals) // 2)`

### Line 187
```text
            low = sum(vals[:half]) / half
```
**What it does:** Store a value in a variable for later use. `low = sum(vals[:half]) / half`

### Line 188
```text
            high = sum(vals[half:]) / max(1, len(vals) - half)
```
**What it does:** Store a value in a variable for later use. `high = sum(vals[half:]) / max(1, len(vals) - half)`

### Line 189
```text
            return {"mean": mean, "zcr": zcr, "low": low, "high": high}
```
**What it does:** Exit this function and send a value back to the caller. `return {"mean": mean, "zcr": zcr, "low": low, "high": high}`

### Line 190
```text
    except Exception:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 191
```text
        return {"mean": 0.1, "zcr": 0.1, "low": 0.1, "high": 0.1}
```
**What it does:** Exit this function and send a value back to the caller. `return {"mean": 0.1, "zcr": 0.1, "low": 0.1, "high": 0.1}`

### Line 192
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 193
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 194
```text
def text_features(text: str) -> dict:
```
**What it does:** Count happy/sad/spam/school words as simple text features.

### Line 195
```text
    """Turn free text into simple word-bucket scores (happy/sad/spam/school)."""
```
**What it does:** One-line documentation string for the next code block.

### Line 196
```text
    words = text.lower().split()
```
**What it does:** Store a value in a variable for later use. `words = text.lower().split()`

### Line 197
```text
    n = max(1, len(words))
```
**What it does:** Store a value in a variable for later use. `n = max(1, len(words))`

### Line 198
```text
    happy = {"happy", "love", "great", "amazing", "good", "smile", "joy"}
```
**What it does:** Store a value in a variable for later use. `happy = {"happy", "love", "great", "amazing", "good", "smile", "joy"}`

### Line 199
```text
    sad = {"sad", "bad", "worst", "hate", "terrible", "cry", "angry"}
```
**What it does:** Store a value in a variable for later use. `sad = {"sad", "bad", "worst", "hate", "terrible", "cry", "angry"}`

### Line 200
```text
    spam = {"free", "win", "prize", "click", "offer", "buy", "urgent"}
```
**What it does:** Store a value in a variable for later use. `spam = {"free", "win", "prize", "click", "offer", "buy", "urgent"}`

### Line 201
```text
    school = {"school", "exam", "class", "teacher", "holiday", "timing", "bell"}
```
**What it does:** Store a value in a variable for later use. `school = {"school", "exam", "class", "teacher", "holiday", "timing", "bell"}`

### Line 202
```text
    return {
```
**What it does:** Exit this function and send a value back to the caller. `return {`

### Line 203
```text
        "len": min(1.0, len(words) / 50.0),
```
**What it does:** Step inside `text_features()`: `"len": min(1.0, len(words) / 50.0),`

### Line 204
```text
        "happy": sum(w in happy for w in words) / n,
```
**What it does:** Step inside `text_features()`: `"happy": sum(w in happy for w in words) / n,`

### Line 205
```text
        "sad": sum(w in sad for w in words) / n,
```
**What it does:** Step inside `text_features()`: `"sad": sum(w in sad for w in words) / n,`

### Line 206
```text
        "spam": sum(w in spam for w in words) / n,
```
**What it does:** Step inside `text_features()`: `"spam": sum(w in spam for w in words) / n,`

### Line 207
```text
        "school": sum(w in school for w in words) / n,
```
**What it does:** Step inside `text_features()`: `"school": sum(w in school for w in words) / n,`

### Line 208
```text
    }
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 209
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 210
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 211
```text
def feat_dist(a: dict, b: dict) -> float:
```
**What it does:** Measure how different two feature dictionaries are (Euclidean distance).

### Line 212
```text
    """Euclidean distance between two feature dictionaries."""
```
**What it does:** One-line documentation string for the next code block.

### Line 213
```text
    keys = sorted(set(a) | set(b))
```
**What it does:** Store a value in a variable for later use. `keys = sorted(set(a) | set(b))`

### Line 214
```text
    return math.sqrt(sum((a.get(k, 0.0) - b.get(k, 0.0)) ** 2 for k in keys))
```
**What it does:** Exit this function and send a value back to the caller. `return math.sqrt(sum((a.get(k, 0.0) - b.get(k, 0.0)) ** 2 for k in keys))`

### Line 215
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 216
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 217
```text
def collect_training():
```
**What it does:** Load every labeled sample from sample_data/<label>/.

### Line 218
```text
    """Load every labeled sample under sample_data/<label>/."""
```
**What it does:** One-line documentation string for the next code block.

### Line 219
```text
    rows = []
```
**What it does:** Store a value in a variable for later use. `rows = []`

### Line 220
```text
    for lab in LABELS:
```
**What it does:** Loop: repeat the indented block for each item. `for lab in LABELS:`

### Line 221
```text
        folder = SAMPLE / lab
```
**What it does:** Store a value in a variable for later use. `folder = SAMPLE / lab`

### Line 222
```text
        if not folder.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not folder.exists():`

### Line 223
```text
            continue
```
**What it does:** Skip the rest of this loop body and go to the next item.

### Line 224
```text
        for path in sorted(folder.glob("*")):
```
**What it does:** Loop: repeat the indented block for each item. `for path in sorted(folder.glob("*")):`

### Line 225
```text
            suf = path.suffix.lower()
```
**What it does:** Store a value in a variable for later use. `suf = path.suffix.lower()`

### Line 226
```text
            if suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:`

### Line 227
```text
                rows.append((lab, load_image_features(path), path))
```
**What it does:** Step inside `collect_training()`: `rows.append((lab, load_image_features(path), path))`

### Line 228
```text
            elif suf == ".wav":
```
**What it does:** Else-if branch: another condition to check. Code: `elif suf == ".wav":`

### Line 229
```text
                rows.append((lab, load_audio_features(path), path))
```
**What it does:** Step inside `collect_training()`: `rows.append((lab, load_audio_features(path), path))`

### Line 230
```text
            elif suf in {".txt", ".md", ".csv"}:
```
**What it does:** Else-if branch: another condition to check. Code: `elif suf in {".txt", ".md", ".csv"}:`

### Line 231
```text
                rows.append(
```
**What it does:** Step inside `collect_training()`: `rows.append(`

### Line 232
```text
                    (
```
**What it does:** Step inside `collect_training()`: `(`

### Line 233
```text
                        lab,
```
**What it does:** Step inside `collect_training()`: `lab,`

### Line 234
```text
                        text_features(path.read_text(encoding="utf-8", errors="ignore")),
```
**What it does:** Step inside `collect_training()`: `text_features(path.read_text(encoding="utf-8", errors="ignore")),`

### Line 235
```text
                        path,
```
**What it does:** Step inside `collect_training()`: `path,`

### Line 236
```text
                    )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 237
```text
                )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 238
```text
    return rows
```
**What it does:** Exit this function and send a value back to the caller. `return rows`

### Line 239
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 240
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 241
```text
def classify(features, training):
```
**What it does:** Pick the nearest training sample’s label (beginner k-NN style).

### Line 242
```text
    """Nearest-neighbor label + confidence (teaching-friendly, not production AI)."""
```
**What it does:** One-line documentation string for the next code block.

### Line 243
```text
    if not training:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not training:`

### Line 244
```text
        if features.get("spam", 0) > 0.05 and "spam" in LABELS:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if features.get("spam", 0) > 0.05 and "spam" in LABELS:`

### Line 245
```text
            return "spam", 0.6, "rule"
```
**What it does:** Exit this function and send a value back to the caller. `return "spam", 0.6, "rule"`

### Line 246
```text
        if features.get("sad", 0) > features.get("happy", 0) and "sad" in LABELS:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if features.get("sad", 0) > features.get("happy", 0) and "sad" in LABELS:`

### Line 247
```text
            return "sad", 0.6, "rule"
```
**What it does:** Exit this function and send a value back to the caller. `return "sad", 0.6, "rule"`

### Line 248
```text
        return (LABELS[0] if LABELS else "unknown"), 0.55, "rule"
```
**What it does:** Exit this function and send a value back to the caller. `return (LABELS[0] if LABELS else "unknown"), 0.55, "rule"`

### Line 249
```text
    best_lab, best_d, best_name, second = "unknown", 1e9, "", 1e9
```
**What it does:** Step inside `classify()`: `best_lab, best_d, best_name, second = "unknown", 1e9, "", 1e9`

### Line 250
```text
    for lab, feats, path in training:
```
**What it does:** Loop: repeat the indented block for each item. `for lab, feats, path in training:`

### Line 251
```text
        d = feat_dist(features, feats)
```
**What it does:** Store a value in a variable for later use. `d = feat_dist(features, feats)`

### Line 252
```text
        if d < best_d:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if d < best_d:`

### Line 253
```text
            second = best_d
```
**What it does:** Store a value in a variable for later use. `second = best_d`

### Line 254
```text
            best_d, best_lab, best_name = d, lab, path.name
```
**What it does:** Step inside `classify()`: `best_d, best_lab, best_name = d, lab, path.name`

### Line 255
```text
        elif d < second:
```
**What it does:** Else-if branch: another condition to check. Code: `elif d < second:`

### Line 256
```text
            second = d
```
**What it does:** Store a value in a variable for later use. `second = d`

### Line 257
```text
    conf = (
```
**What it does:** Store a value in a variable for later use. `conf = (`

### Line 258
```text
        0.99
```
**What it does:** Step inside `classify()`: `0.99`

### Line 259
```text
        if best_d <= 1e-12
```
**What it does:** Decision: run the next indented block only when this condition is true. `if best_d <= 1e-12`

### Line 260
```text
        else max(0.55, min(0.99, second / (best_d + second + 1e-9)))
```
**What it does:** Step inside `classify()`: `else max(0.55, min(0.99, second / (best_d + second + 1e-9)))`

### Line 261
```text
    )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 262
```text
    return best_lab, conf, best_name
```
**What it does:** Exit this function and send a value back to the caller. `return best_lab, conf, best_name`

### Line 263
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 264
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 265
```text
def tiny_net_scores(features):
```
**What it does:** Fake a tiny neural net for TensorFlow-themed teaching projects.

### Line 266
```text
    """Tiny fake 'neural net' scores for TensorFlow-themed teaching projects."""
```
**What it does:** One-line documentation string for the next code block.

### Line 267
```text
    vec = [
```
**What it does:** Store a value in a variable for later use. `vec = [`

### Line 268
```text
        features.get(k, 0.0)
```
**What it does:** Step inside `tiny_net_scores()`: `features.get(k, 0.0)`

### Line 269
```text
        for k in (
```
**What it does:** Loop: repeat the indented block for each item. `for k in (`

### Line 270
```text
            "mean", "r", "g", "b", "edge", "zcr", "low", "high",
```
**What it does:** Step inside `tiny_net_scores()`: `"mean", "r", "g", "b", "edge", "zcr", "low", "high",`

### Line 271
```text
            "happy", "sad", "spam", "school", "len",
```
**What it does:** Step inside `tiny_net_scores()`: `"happy", "sad", "spam", "school", "len",`

### Line 272
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 273
```text
    ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 274
```text
    while len(vec) < 13:
```
**What it does:** Loop: keep repeating until the condition becomes false. `while len(vec) < 13:`

### Line 275
```text
        vec.append(0.0)
```
**What it does:** Step inside `tiny_net_scores()`: `vec.append(0.0)`

### Line 276
```text
    scores = {}
```
**What it does:** Store a value in a variable for later use. `scores = {}`

### Line 277
```text
    for i, lab in enumerate(LABELS):
```
**What it does:** Loop: repeat the indented block for each item. `for i, lab in enumerate(LABELS):`

### Line 278
```text
        random.seed(100 + i)
```
**What it does:** Step inside `tiny_net_scores()`: `random.seed(100 + i)`

### Line 279
```text
        w = [random.uniform(-1, 1) for _ in vec]
```
**What it does:** Store a value in a variable for later use. `w = [random.uniform(-1, 1) for _ in vec]`

### Line 280
```text
        bias = (sum(ord(c) for c in lab) % 7) / 10.0
```
**What it does:** Store a value in a variable for later use. `bias = (sum(ord(c) for c in lab) % 7) / 10.0`

### Line 281
```text
        scores[lab] = sum(a * b for a, b in zip(vec, w)) + bias
```
**What it does:** Step inside `tiny_net_scores()`: `scores[lab] = sum(a * b for a, b in zip(vec, w)) + bias`

### Line 282
```text
    if "angry" in scores and features.get("r", 0) > 0.45:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "angry" in scores and features.get("r", 0) > 0.45:`

### Line 283
```text
        scores["angry"] += 0.5
```
**What it does:** Step inside `tiny_net_scores()`: `scores["angry"] += 0.5`

### Line 284
```text
    if "sad" in scores and features.get("b", 0) > 0.4:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "sad" in scores and features.get("b", 0) > 0.4:`

### Line 285
```text
        scores["sad"] += 0.4
```
**What it does:** Step inside `tiny_net_scores()`: `scores["sad"] += 0.4`

### Line 286
```text
    if "calm" in scores and features.get("g", 0) > 0.4:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "calm" in scores and features.get("g", 0) > 0.4:`

### Line 287
```text
        scores["calm"] += 0.4
```
**What it does:** Step inside `tiny_net_scores()`: `scores["calm"] += 0.4`

### Line 288
```text
    if "happy" in scores and features.get("mean", 0) > 0.55:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "happy" in scores and features.get("mean", 0) > 0.55:`

### Line 289
```text
        scores["happy"] += 0.35
```
**What it does:** Step inside `tiny_net_scores()`: `scores["happy"] += 0.35`

### Line 290
```text
    if "star" in scores and features.get("mean", 0) > 0.5:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "star" in scores and features.get("mean", 0) > 0.5:`

### Line 291
```text
        scores["star"] += 0.2
```
**What it does:** Step inside `tiny_net_scores()`: `scores["star"] += 0.2`

### Line 292
```text
    if "car" in scores and features.get("edge", 0) > 0.08:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "car" in scores and features.get("edge", 0) > 0.08:`

### Line 293
```text
        scores["car"] += 0.15
```
**What it does:** Step inside `tiny_net_scores()`: `scores["car"] += 0.15`

### Line 294
```text
    return scores
```
**What it does:** Exit this function and send a value back to the caller. `return scores`

### Line 295
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 296
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 297
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 298
```text
# LIVE: webcam capture (OpenCV)
```
**What it does:** Comment for humans: LIVE: webcam capture (OpenCV)

### Line 299
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 300
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 301
```text
def open_camera():
```
**What it does:** Try Windows camera backends until a webcam actually gives frames.

### Line 302
```text
    """Try several Windows camera backends until one gives frames."""
```
**What it does:** One-line documentation string for the next code block.

### Line 303
```text
    if cv2 is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if cv2 is None:`

### Line 304
```text
        raise RuntimeError(
```
**What it does:** Stop with an error message so the caller can show a friendly tip. `raise RuntimeError(`

### Line 305
```text
            "OpenCV is not installed. Run:\n"
```
**What it does:** Step inside `open_camera()`: `"OpenCV is not installed. Run:\n"`

### Line 306
```text
            "  python -m pip install opencv-python"
```
**What it does:** Step inside `open_camera()`: `"  python -m pip install opencv-python"`

### Line 307
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 308
```text
    backends = []
```
**What it does:** Store a value in a variable for later use. `backends = []`

### Line 309
```text
    if hasattr(cv2, "CAP_DSHOW"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if hasattr(cv2, "CAP_DSHOW"):`

### Line 310
```text
        backends.append(("DSHOW", cv2.CAP_DSHOW))
```
**What it does:** Step inside `open_camera()`: `backends.append(("DSHOW", cv2.CAP_DSHOW))`

### Line 311
```text
    if hasattr(cv2, "CAP_MSMF"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if hasattr(cv2, "CAP_MSMF"):`

### Line 312
```text
        backends.append(("MSMF", cv2.CAP_MSMF))
```
**What it does:** Step inside `open_camera()`: `backends.append(("MSMF", cv2.CAP_MSMF))`

### Line 313
```text
    backends.append(("ANY", cv2.CAP_ANY))
```
**What it does:** Step inside `open_camera()`: `backends.append(("ANY", cv2.CAP_ANY))`

### Line 314
```text
    tried = []
```
**What it does:** Store a value in a variable for later use. `tried = []`

### Line 315
```text
    for name, backend in backends:
```
**What it does:** Loop: repeat the indented block for each item. `for name, backend in backends:`

### Line 316
```text
        for index in (0, 1):
```
**What it does:** Loop: repeat the indented block for each item. `for index in (0, 1):`

### Line 317
```text
            cap = cv2.VideoCapture(index, backend)
```
**What it does:** Store a value in a variable for later use. `cap = cv2.VideoCapture(index, backend)`

### Line 318
```text
            if cap is not None and cap.isOpened():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if cap is not None and cap.isOpened():`

### Line 319
```text
                ok, frame = cap.read()
```
**What it does:** Step inside `open_camera()`: `ok, frame = cap.read()`

### Line 320
```text
                if ok and frame is not None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if ok and frame is not None:`

### Line 321
```text
                    return cv2, cap, f"{name}:index{index}"
```
**What it does:** Exit this function and send a value back to the caller. `return cv2, cap, f"{name}:index{index}"`

### Line 322
```text
                cap.release()
```
**What it does:** Step inside `open_camera()`: `cap.release()`

### Line 323
```text
            tried.append(f"{name}:{index}")
```
**What it does:** Step inside `open_camera()`: `tried.append(f"{name}:{index}")`

### Line 324
```text
    raise RuntimeError("Could not open webcam. Tried: " + "; ".join(tried))
```
**What it does:** Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("Could not open webcam. Tried: " + "; ".join(tried))`

### Line 325
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 326
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 327
```text
def capture_from_camera(prompt: str = "SPACE=snap  Q=quit") -> Path:
```
**What it does:** Show a live preview, snap a photo, save output/camera_capture.png.

### Line 328
```text
    """Open the webcam, let the user snap a photo, save PNG under output/."""
```
**What it does:** One-line documentation string for the next code block.

### Line 329
```text
    cv2_mod, cap, opened_as = open_camera()
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod, cap, opened_as = open_camera()`

### Line 330
```text
    ensure_out()
```
**What it does:** Step inside `capture_from_camera()`: `ensure_out()`

### Line 331
```text
    print("Camera opened:", opened_as)
```
**What it does:** Show a message on the screen for the student. `print("Camera opened:", opened_as)`

### Line 332
```text
    print(prompt)
```
**What it does:** Show a message on the screen for the student. `print(prompt)`

### Line 333
```text
    print("Look at the camera. Press SPACE in the preview window (or wait 5s).")
```
**What it does:** Show a message on the screen for the student. `print("Look at the camera. Press SPACE in the preview window (or wait 5s).")`

### Line 334
```text
    window = "AI Portfolio Camera"
```
**What it does:** Store a value in a variable for later use. `window = "AI Portfolio Camera"`

### Line 335
```text
    frame = None
```
**What it does:** Store a value in a variable for later use. `frame = None`

### Line 336
```text
    use_gui = True
```
**What it does:** Store a value in a variable for later use. `use_gui = True`

### Line 337
```text
    try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 338
```text
        cv2_mod.namedWindow(window, cv2_mod.WINDOW_NORMAL)
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.namedWindow(window, cv2_mod.WINDOW_NORMAL)`

### Line 339
```text
        cv2_mod.resizeWindow(window, 720, 540)
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.resizeWindow(window, 720, 540)`

### Line 340
```text
    except Exception:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 341
```text
        use_gui = False
```
**What it does:** Store a value in a variable for later use. `use_gui = False`

### Line 342
```text
        print("Preview window unavailable. Auto-capture in 3 seconds...")
```
**What it does:** Show a message on the screen for the student. `print("Preview window unavailable. Auto-capture in 3 seconds...")`

### Line 343
```text
        time.sleep(3)
```
**What it does:** Step inside `capture_from_camera()`: `time.sleep(3)`

### Line 344
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 345
```text
    start = time.time()
```
**What it does:** Store a value in a variable for later use. `start = time.time()`

### Line 346
```text
    try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 347
```text
        while True:
```
**What it does:** Loop: keep repeating until the condition becomes false. `while True:`

### Line 348
```text
            ok, img = cap.read()
```
**What it does:** Step inside `capture_from_camera()`: `ok, img = cap.read()`

### Line 349
```text
            if not ok or img is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not ok or img is None:`

### Line 350
```text
                if time.time() - start > 4:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if time.time() - start > 4:`

### Line 351
```text
                    raise RuntimeError("Camera opened but no frames arrived.")
```
**What it does:** Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("Camera opened but no frames arrived.")`

### Line 352
```text
                continue
```
**What it does:** Skip the rest of this loop body and go to the next item.

### Line 353
```text
            display = img.copy()
```
**What it does:** Store a value in a variable for later use. `display = img.copy()`

### Line 354
```text
            h, w = display.shape[:2]
```
**What it does:** Step inside `capture_from_camera()`: `h, w = display.shape[:2]`

### Line 355
```text
            # Guide box — center region where the subject should be
```
**What it does:** Comment for humans: Guide box — center region where the subject should be

### Line 356
```text
            x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)
```
**What it does:** Step inside `capture_from_camera()`: `x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)`

### Line 357
```text
            cv2_mod.rectangle(display, (x0, y0), (x1, y1), (0, 255, 0), 2)
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.rectangle(display, (x0, y0), (x1, y1), (0, 255, 0), 2)`

### Line 358
```text
            cv2_mod.putText(
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.putText(`

### Line 359
```text
                display,
```
**What it does:** Step inside `capture_from_camera()`: `display,`

### Line 360
```text
                prompt[:40],
```
**What it does:** Step inside `capture_from_camera()`: `prompt[:40],`

### Line 361
```text
                (20, 30),
```
**What it does:** Step inside `capture_from_camera()`: `(20, 30),`

### Line 362
```text
                cv2_mod.FONT_HERSHEY_SIMPLEX,
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.FONT_HERSHEY_SIMPLEX,`

### Line 363
```text
                0.7,
```
**What it does:** Step inside `capture_from_camera()`: `0.7,`

### Line 364
```text
                (0, 255, 0),
```
**What it does:** Step inside `capture_from_camera()`: `(0, 255, 0),`

### Line 365
```text
                2,
```
**What it does:** Step inside `capture_from_camera()`: `2,`

### Line 366
```text
            )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 367
```text
            if use_gui:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if use_gui:`

### Line 368
```text
                cv2_mod.imshow(window, display)
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.imshow(window, display)`

### Line 369
```text
                key = cv2_mod.waitKey(1) & 0xFF
```
**What it does:** Store a value in a variable for later use. `key = cv2_mod.waitKey(1) & 0xFF`

### Line 370
```text
                if key in (ord(" "), 13):  # space or enter
```
**What it does:** Decision: run the next indented block only when this condition is true. `if key in (ord(" "), 13):  # space or enter`

### Line 371
```text
                    frame = img
```
**What it does:** Store a value in a variable for later use. `frame = img`

### Line 372
```text
                    break
```
**What it does:** Leave the nearest loop immediately.

### Line 373
```text
                if key in (ord("q"), 27):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if key in (ord("q"), 27):`

### Line 374
```text
                    raise RuntimeError("Camera capture cancelled.")
```
**What it does:** Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("Camera capture cancelled.")`

### Line 375
```text
            else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 376
```text
                frame = img
```
**What it does:** Store a value in a variable for later use. `frame = img`

### Line 377
```text
                break
```
**What it does:** Leave the nearest loop immediately.

### Line 378
```text
            # Safety auto-snap after 12 seconds so demos never hang forever
```
**What it does:** Comment for humans: Safety auto-snap after 12 seconds so demos never hang forever

### Line 379
```text
            if time.time() - start > 12:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if time.time() - start > 12:`

### Line 380
```text
                frame = img
```
**What it does:** Store a value in a variable for later use. `frame = img`

### Line 381
```text
                print("Auto-snapped after timeout.")
```
**What it does:** Show a message on the screen for the student. `print("Auto-snapped after timeout.")`

### Line 382
```text
                break
```
**What it does:** Leave the nearest loop immediately.

### Line 383
```text
    finally:
```
**What it does:** Always run this cleanup (close camera windows) even if an error happened.

### Line 384
```text
        cap.release()
```
**What it does:** Step inside `capture_from_camera()`: `cap.release()`

### Line 385
```text
        if use_gui:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if use_gui:`

### Line 386
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 387
```text
                cv2_mod.destroyWindow(window)
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.destroyWindow(window)`

### Line 388
```text
            except Exception:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 389
```text
                pass
```
**What it does:** Do nothing placeholder (keeps syntax valid).

### Line 390
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 391
```text
                cv2_mod.destroyAllWindows()
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.destroyAllWindows()`

### Line 392
```text
            except Exception:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 393
```text
                pass
```
**What it does:** Do nothing placeholder (keeps syntax valid).

### Line 394
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 395
```text
    if frame is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if frame is None:`

### Line 396
```text
        raise RuntimeError("No camera frame captured.")
```
**What it does:** Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("No camera frame captured.")`

### Line 397
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 398
```text
    # Crop to the guide box and convert BGR → RGB for Pillow / PNG
```
**What it does:** Comment for humans: Crop to the guide box and convert BGR → RGB for Pillow / PNG

### Line 399
```text
    h, w = frame.shape[:2]
```
**What it does:** Step inside `capture_from_camera()`: `h, w = frame.shape[:2]`

### Line 400
```text
    x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)
```
**What it does:** Step inside `capture_from_camera()`: `x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)`

### Line 401
```text
    crop = frame[y0:y1, x0:x1]
```
**What it does:** Store a value in a variable for later use. `crop = frame[y0:y1, x0:x1]`

### Line 402
```text
    rgb = cv2_mod.cvtColor(crop, cv2_mod.COLOR_BGR2RGB)
```
**What it does:** Store a value in a variable for later use. `rgb = cv2_mod.cvtColor(crop, cv2_mod.COLOR_BGR2RGB)`

### Line 403
```text
    if Image is not None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if Image is not None:`

### Line 404
```text
        Image.fromarray(rgb).save(CAMERA_CAPTURE)
```
**What it does:** Step inside `capture_from_camera()`: `Image.fromarray(rgb).save(CAMERA_CAPTURE)`

### Line 405
```text
    else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 406
```text
        # Save with OpenCV if Pillow missing
```
**What it does:** Comment for humans: Save with OpenCV if Pillow missing

### Line 407
```text
        cv2_mod.imwrite(str(CAMERA_CAPTURE), crop)
```
**What it does:** Step inside `capture_from_camera()`: `cv2_mod.imwrite(str(CAMERA_CAPTURE), crop)`

### Line 408
```text
    print("Camera photo saved:", CAMERA_CAPTURE)
```
**What it does:** Show a message on the screen for the student. `print("Camera photo saved:", CAMERA_CAPTURE)`

### Line 409
```text
    return CAMERA_CAPTURE
```
**What it does:** Exit this function and send a value back to the caller. `return CAMERA_CAPTURE`

### Line 410
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 411
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 412
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 413
```text
# LIVE: microphone record + optional speech-to-text
```
**What it does:** Comment for humans: LIVE: microphone record + optional speech-to-text

### Line 414
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 415
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 416
```text
def record_microphone(seconds: float = 3.0, path: Path | None = None) -> Path:
```
**What it does:** Record a few seconds from the mic into output/mic_capture.wav.

### Line 417
```text
    """Record mono 16-bit WAV from the default microphone."""
```
**What it does:** One-line documentation string for the next code block.

### Line 418
```text
    if sd is None or np is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if sd is None or np is None:`

### Line 419
```text
        raise RuntimeError(
```
**What it does:** Stop with an error message so the caller can show a friendly tip. `raise RuntimeError(`

### Line 420
```text
            "Microphone packages missing. Run:\n"
```
**What it does:** Step inside `record_microphone()`: `"Microphone packages missing. Run:\n"`

### Line 421
```text
            "  python -m pip install sounddevice numpy"
```
**What it does:** Step inside `record_microphone()`: `"  python -m pip install sounddevice numpy"`

### Line 422
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 423
```text
    ensure_out()
```
**What it does:** Step inside `record_microphone()`: `ensure_out()`

### Line 424
```text
    out = path or MIC_CAPTURE
```
**What it does:** Store a value in a variable for later use. `out = path or MIC_CAPTURE`

### Line 425
```text
    sample_rate = 16000
```
**What it does:** Store a value in a variable for later use. `sample_rate = 16000`

### Line 426
```text
    print(f"Recording {seconds:.1f}s from microphone... Speak now!")
```
**What it does:** Show a message on the screen for the student. `print(f"Recording {seconds:.1f}s from microphone... Speak now!")`

### Line 427
```text
    audio = sd.rec(
```
**What it does:** Store a value in a variable for later use. `audio = sd.rec(`

### Line 428
```text
        int(seconds * sample_rate),
```
**What it does:** Step inside `record_microphone()`: `int(seconds * sample_rate),`

### Line 429
```text
        samplerate=sample_rate,
```
**What it does:** Store a value in a variable for later use. `samplerate=sample_rate,`

### Line 430
```text
        channels=1,
```
**What it does:** Store a value in a variable for later use. `channels=1,`

### Line 431
```text
        dtype="float32",
```
**What it does:** Store a value in a variable for later use. `dtype="float32",`

### Line 432
```text
    )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 433
```text
    sd.wait()
```
**What it does:** Step inside `record_microphone()`: `sd.wait()`

### Line 434
```text
    # Convert float -1..1 to int16 PCM and write a standard WAV
```
**What it does:** Comment for humans: Convert float -1..1 to int16 PCM and write a standard WAV

### Line 435
```text
    pcm = np.clip(audio.flatten(), -1.0, 1.0)
```
**What it does:** Store a value in a variable for later use. `pcm = np.clip(audio.flatten(), -1.0, 1.0)`

### Line 436
```text
    pcm_i16 = (pcm * 32767.0).astype(np.int16)
```
**What it does:** Store a value in a variable for later use. `pcm_i16 = (pcm * 32767.0).astype(np.int16)`

### Line 437
```text
    with wave.open(str(out), "wb") as w:
```
**What it does:** Open a resource (file/mic) safely and close it automatically. `with wave.open(str(out), "wb") as w:`

### Line 438
```text
        w.setnchannels(1)
```
**What it does:** Step inside `record_microphone()`: `w.setnchannels(1)`

### Line 439
```text
        w.setsampwidth(2)
```
**What it does:** Step inside `record_microphone()`: `w.setsampwidth(2)`

### Line 440
```text
        w.setframerate(sample_rate)
```
**What it does:** Step inside `record_microphone()`: `w.setframerate(sample_rate)`

### Line 441
```text
        w.writeframes(pcm_i16.tobytes())
```
**What it does:** Step inside `record_microphone()`: `w.writeframes(pcm_i16.tobytes())`

### Line 442
```text
    print("Mic clip saved:", out)
```
**What it does:** Show a message on the screen for the student. `print("Mic clip saved:", out)`

### Line 443
```text
    return out
```
**What it does:** Exit this function and send a value back to the caller. `return out`

### Line 444
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 445
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 446
```text
def speech_to_text(seconds: float = 4.0) -> str:
```
**What it does:** Listen with the mic and convert speech to text (or type as fallback).

### Line 447
```text
    """Listen on the mic and return recognized text (Google web API if online).
```
**What it does:** Start of a documentation string (explains the file or function).

### Line 448
```text
 
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 449
```text
    Falls back to typed input if SpeechRecognition/mic is unavailable.
```
**What it does:** Continuation of the documentation string (still comments for humans, not run as code).

### Line 450
```text
    """
```
**What it does:** End of the documentation string.

### Line 451
```text
    if sr is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if sr is None:`

### Line 452
```text
        print("SpeechRecognition not installed — type instead.")
```
**What it does:** Show a message on the screen for the student. `print("SpeechRecognition not installed — type instead.")`

### Line 453
```text
        print("  pip install SpeechRecognition")
```
**What it does:** Show a message on the screen for the student. `print("  pip install SpeechRecognition")`

### Line 454
```text
        return ask("Type what you would say: ")
```
**What it does:** Exit this function and send a value back to the caller. `return ask("Type what you would say: ")`

### Line 455
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 456
```text
    recognizer = sr.Recognizer()
```
**What it does:** Store a value in a variable for later use. `recognizer = sr.Recognizer()`

### Line 457
```text
    try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 458
```text
        with sr.Microphone() as source:
```
**What it does:** Open a resource (file/mic) safely and close it automatically. `with sr.Microphone() as source:`

### Line 459
```text
            print(f"Listening (~{seconds:.0f}s)... Speak clearly.")
```
**What it does:** Show a message on the screen for the student. `print(f"Listening (~{seconds:.0f}s)... Speak clearly.")`

### Line 460
```text
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
```
**What it does:** Step inside `speech_to_text()`: `recognizer.adjust_for_ambient_noise(source, duration=0.4)`

### Line 461
```text
            audio = recognizer.listen(source, timeout=seconds + 2, phrase_time_limit=seconds)
```
**What it does:** Store a value in a variable for later use. `audio = recognizer.listen(source, timeout=seconds + 2, phrase_time_limit=seconds)`

### Line 462
```text
        try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 463
```text
            text = recognizer.recognize_google(audio)
```
**What it does:** Store a value in a variable for later use. `text = recognizer.recognize_google(audio)`

### Line 464
```text
            print("Heard:", text)
```
**What it does:** Show a message on the screen for the student. `print("Heard:", text)`

### Line 465
```text
            return text
```
**What it does:** Exit this function and send a value back to the caller. `return text`

### Line 466
```text
        except sr.UnknownValueError:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 467
```text
            print("Could not understand audio.")
```
**What it does:** Show a message on the screen for the student. `print("Could not understand audio.")`

### Line 468
```text
            return ask("Type what you said: ")
```
**What it does:** Exit this function and send a value back to the caller. `return ask("Type what you said: ")`

### Line 469
```text
        except sr.RequestError as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 470
```text
            print("Speech service error:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Speech service error:", exc)`

### Line 471
```text
            return ask("Type what you said: ")
```
**What it does:** Exit this function and send a value back to the caller. `return ask("Type what you said: ")`

### Line 472
```text
    except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 473
```text
        # Microphone access often needs PyAudio; offer record+type path
```
**What it does:** Comment for humans: Microphone access often needs PyAudio; offer record+type path

### Line 474
```text
        print("Live speech failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Live speech failed:", exc)`

### Line 475
```text
        print("Tip: pip install SpeechRecognition pyaudio   (or type below)")
```
**What it does:** Show a message on the screen for the student. `print("Tip: pip install SpeechRecognition pyaudio   (or type below)")`

### Line 476
```text
        try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 477
```text
            # Still capture a WAV for feature-based projects
```
**What it does:** Comment for humans: Still capture a WAV for feature-based projects

### Line 478
```text
            record_microphone(seconds=min(3.0, seconds))
```
**What it does:** Step inside `speech_to_text()`: `record_microphone(seconds=min(3.0, seconds))`

### Line 479
```text
        except Exception:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 480
```text
            pass
```
**What it does:** Do nothing placeholder (keeps syntax valid).

### Line 481
```text
        return ask("Type what you would say: ")
```
**What it does:** Exit this function and send a value back to the caller. `return ask("Type what you would say: ")`

### Line 482
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 483
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 484
```text
def pick_sample(training):
```
**What it does:** Let the student choose a numbered demo sample.

### Line 485
```text
    """Let the user choose a numbered demo sample."""
```
**What it does:** One-line documentation string for the next code block.

### Line 486
```text
    if not training:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not training:`

### Line 487
```text
        print("No samples. Run: python generate_samples.py")
```
**What it does:** Show a message on the screen for the student. `print("No samples. Run: python generate_samples.py")`

### Line 488
```text
        return None
```
**What it does:** Exit this function and send a value back to the caller. `return None`

### Line 489
```text
    for i, (_, _, path) in enumerate(training, 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i, (_, _, path) in enumerate(training, 1):`

### Line 490
```text
        print(f"  {i}) {path.name}")
```
**What it does:** Show a message on the screen for the student. `print(f"  {i}) {path.name}")`

### Line 491
```text
    raw = ask("Sample number: ")
```
**What it does:** Store a value in a variable for later use. `raw = ask("Sample number: ")`

### Line 492
```text
    if raw.isdigit() and 1 <= int(raw) <= len(training):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if raw.isdigit() and 1 <= int(raw) <= len(training):`

### Line 493
```text
        return training[int(raw) - 1]
```
**What it does:** Exit this function and send a value back to the caller. `return training[int(raw) - 1]`

### Line 494
```text
    return training[0]
```
**What it does:** Exit this function and send a value back to the caller. `return training[0]`

### Line 495
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 496
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 497
```text
def save_result(source, lab, conf):
```
**What it does:** Write the last prediction into output/last_result.csv.

### Line 498
```text
    """Write the last prediction to output/last_result.csv."""
```
**What it does:** One-line documentation string for the next code block.

### Line 499
```text
    ensure_out()
```
**What it does:** Step inside `save_result()`: `ensure_out()`

### Line 500
```text
    with (OUT / "last_result.csv").open("w", newline="", encoding="utf-8") as f:
```
**What it does:** Open a resource (file/mic) safely and close it automatically. `with (OUT / "last_result.csv").open("w", newline="", encoding="utf-8") as f:`

### Line 501
```text
        w = csv.writer(f)
```
**What it does:** Store a value in a variable for later use. `w = csv.writer(f)`

### Line 502
```text
        w.writerow(["source", "label", "confidence"])
```
**What it does:** Step inside `save_result()`: `w.writerow(["source", "label", "confidence"])`

### Line 503
```text
        w.writerow([source, lab, conf])
```
**What it does:** Step inside `save_result()`: `w.writerow([source, lab, conf])`

### Line 504
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 505
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 506
```text
def print_result(source, lab, conf, nearest, features):
```
**What it does:** Pretty-print the prediction, confidence, meaning, and features.

### Line 507
```text
    """Shared pretty printer for classification results."""
```
**What it does:** One-line documentation string for the next code block.

### Line 508
```text
    print("")
```
**What it does:** Show a message on the screen for the student. `print("")`

### Line 509
```text
    print("RESULT")
```
**What it does:** Show a message on the screen for the student. `print("RESULT")`

### Line 510
```text
    print("------")
```
**What it does:** Show a message on the screen for the student. `print("------")`

### Line 511
```text
    print("Source:", source)
```
**What it does:** Show a message on the screen for the student. `print("Source:", source)`

### Line 512
```text
    print("Prediction:", lab)
```
**What it does:** Show a message on the screen for the student. `print("Prediction:", lab)`

### Line 513
```text
    print(f"Confidence: {conf:.0%}")
```
**What it does:** Show a message on the screen for the student. `print(f"Confidence: {conf:.0%}")`

### Line 514
```text
    print("Detail:", nearest)
```
**What it does:** Show a message on the screen for the student. `print("Detail:", nearest)`

### Line 515
```text
    print("Meaning:", DEMO_MAP.get(lab, lab))
```
**What it does:** Show a message on the screen for the student. `print("Meaning:", DEMO_MAP.get(lab, lab))`

### Line 516
```text
    print("Features:", features)
```
**What it does:** Show a message on the screen for the student. `print("Features:", features)`

### Line 517
```text
    save_result(source, lab, conf)
```
**What it does:** Step inside `print_result()`: `save_result(source, lab, conf)`

### Line 518
```text
    print("Kid meaning:", SUMMARY)
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning:", SUMMARY)`

### Line 519
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 520
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 521
```text
def classify_path_or_features(path: Path | None, features: dict | None, training, source: str):
```
**What it does:** Run classification on a file path or ready-made features.

### Line 522
```text
    """Classify either a media path or ready-made features and print RESULT."""
```
**What it does:** One-line documentation string for the next code block.

### Line 523
```text
    if features is None and path is not None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if features is None and path is not None:`

### Line 524
```text
        suf = path.suffix.lower()
```
**What it does:** Store a value in a variable for later use. `suf = path.suffix.lower()`

### Line 525
```text
        if suf == ".wav":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if suf == ".wav":`

### Line 526
```text
            features = load_audio_features(path)
```
**What it does:** Store a value in a variable for later use. `features = load_audio_features(path)`

### Line 527
```text
        elif suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
```
**What it does:** Else-if branch: another condition to check. Code: `elif suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:`

### Line 528
```text
            features = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `features = load_image_features(path)`

### Line 529
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 530
```text
            features = text_features(path.read_text(encoding="utf-8", errors="ignore"))
```
**What it does:** Store a value in a variable for later use. `features = text_features(path.read_text(encoding="utf-8", errors="ignore"))`

### Line 531
```text
    if features is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if features is None:`

### Line 532
```text
        features = {}
```
**What it does:** Store a value in a variable for later use. `features = {}`

### Line 533
```text
    if KIND in ("tf_emotion", "tf_sketch"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if KIND in ("tf_emotion", "tf_sketch"):`

### Line 534
```text
        scores = tiny_net_scores(features)
```
**What it does:** Store a value in a variable for later use. `scores = tiny_net_scores(features)`

### Line 535
```text
        lab = max(scores, key=scores.get)
```
**What it does:** Store a value in a variable for later use. `lab = max(scores, key=scores.get)`

### Line 536
```text
        m = max(scores.values())
```
**What it does:** Store a value in a variable for later use. `m = max(scores.values())`

### Line 537
```text
        exps = {k: math.exp(v - m) for k, v in scores.items()}
```
**What it does:** Store a value in a variable for later use. `exps = {k: math.exp(v - m) for k, v in scores.items()}`

### Line 538
```text
        conf = exps[lab] / max(1e-9, sum(exps.values()))
```
**What it does:** Store a value in a variable for later use. `conf = exps[lab] / max(1e-9, sum(exps.values()))`

### Line 539
```text
        nearest = "tiny-net"
```
**What it does:** Store a value in a variable for later use. `nearest = "tiny-net"`

### Line 540
```text
        print("Scores:", {k: round(v, 3) for k, v in scores.items()})
```
**What it does:** Show a message on the screen for the student. `print("Scores:", {k: round(v, 3) for k, v in scores.items()})`

### Line 541
```text
    else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 542
```text
        lab, conf, nearest = classify(features, training)
```
**What it does:** Step inside `classify_path_or_features()`: `lab, conf, nearest = classify(features, training)`

### Line 543
```text
    print_result(source, lab, conf, nearest, features)
```
**What it does:** Step inside `classify_path_or_features()`: `print_result(source, lab, conf, nearest, features)`

### Line 544
```text
    return lab, conf
```
**What it does:** Exit this function and send a value back to the caller. `return lab, conf`

### Line 545
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 546
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 547
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 548
```text
# Portfolio checklist mini-app
```
**What it does:** Comment for humans: Portfolio checklist mini-app

### Line 549
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 550
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 551
```text
def run_portfolio():
```
**What it does:** Interactive checklist for portfolio builder projects.

### Line 552
```text
    """Checklist / notes for a range of projects (portfolio builders)."""
```
**What it does:** One-line documentation string for the next code block.

### Line 553
```text
    start, end = META.get("range", [1, 9])
```
**What it does:** Step inside `run_portfolio()`: `start, end = META.get("range", [1, 9])`

### Line 554
```text
    state_path = OUT / "portfolio_state.json"
```
**What it does:** Store a value in a variable for later use. `state_path = OUT / "portfolio_state.json"`

### Line 555
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 556
```text
    def load():
```
**What it does:** Define function `load` — a reusable block of steps.

### Line 557
```text
        if state_path.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if state_path.exists():`

### Line 558
```text
            return json.loads(state_path.read_text(encoding="utf-8"))
```
**What it does:** Exit this function and send a value back to the caller. `return json.loads(state_path.read_text(encoding="utf-8"))`

### Line 559
```text
        return {"done": {}, "notes": {}}
```
**What it does:** Exit this function and send a value back to the caller. `return {"done": {}, "notes": {}}`

### Line 560
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 561
```text
    def save(st):
```
**What it does:** Define function `save` — a reusable block of steps.

### Line 562
```text
        ensure_out()
```
**What it does:** Step inside `save()`: `ensure_out()`

### Line 563
```text
        state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")
```
**What it does:** Step inside `save()`: `state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")`

### Line 564
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 565
```text
    st = load()
```
**What it does:** Store a value in a variable for later use. `st = load()`

### Line 566
```text
    print(TITLE)
```
**What it does:** Show a message on the screen for the student. `print(TITLE)`

### Line 567
```text
    print("Checklist for projects", start, "to", end)
```
**What it does:** Show a message on the screen for the student. `print("Checklist for projects", start, "to", end)`

### Line 568
```text
    print("1) Mark done  2) Show checklist  3) Summary report  4) Quit")
```
**What it does:** Show a message on the screen for the student. `print("1) Mark done  2) Show checklist  3) Summary report  4) Quit")`

### Line 569
```text
    c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 570
```text
    if c == "1":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "1":`

### Line 571
```text
        n = ask(f"Project number ({start}-{end}): ")
```
**What it does:** Store a value in a variable for later use. `n = ask(f"Project number ({start}-{end}): ")`

### Line 572
```text
        if n.isdigit() and start <= int(n) <= end:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if n.isdigit() and start <= int(n) <= end:`

### Line 573
```text
            st["done"][n] = True
```
**What it does:** Step inside `save()`: `st["done"][n] = True`

### Line 574
```text
            st["notes"][n] = ask("Short note: ")
```
**What it does:** Step inside `save()`: `st["notes"][n] = ask("Short note: ")`

### Line 575
```text
            save(st)
```
**What it does:** Step inside `save()`: `save(st)`

### Line 576
```text
            print("Saved.")
```
**What it does:** Show a message on the screen for the student. `print("Saved.")`

### Line 577
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 578
```text
            print("Invalid")
```
**What it does:** Show a message on the screen for the student. `print("Invalid")`

### Line 579
```text
    elif c == "2":
```
**What it does:** Else-if branch: another condition to check. Code: `elif c == "2":`

### Line 580
```text
        for i in range(start, end + 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i in range(start, end + 1):`

### Line 581
```text
            flag = "[x]" if st["done"].get(str(i)) else "[ ]"
```
**What it does:** Store a value in a variable for later use. `flag = "[x]" if st["done"].get(str(i)) else "[ ]"`

### Line 582
```text
            note = st["notes"].get(str(i), "")
```
**What it does:** Store a value in a variable for later use. `note = st["notes"].get(str(i), "")`

### Line 583
```text
            print(f"{flag} Project {i}: {note}")
```
**What it does:** Show a message on the screen for the student. `print(f"{flag} Project {i}: {note}")`

### Line 584
```text
    elif c == "3":
```
**What it does:** Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 585
```text
        done = sum(1 for i in range(start, end + 1) if st["done"].get(str(i)))
```
**What it does:** Store a value in a variable for later use. `done = sum(1 for i in range(start, end + 1) if st["done"].get(str(i)))`

### Line 586
```text
        total = end - start + 1
```
**What it does:** Store a value in a variable for later use. `total = end - start + 1`

### Line 587
```text
        ensure_out()
```
**What it does:** Step inside `save()`: `ensure_out()`

### Line 588
```text
        report = OUT / "summary_report.txt"
```
**What it does:** Store a value in a variable for later use. `report = OUT / "summary_report.txt"`

### Line 589
```text
        lines = [
```
**What it does:** Store a value in a variable for later use. `lines = [`

### Line 590
```text
            f"Portfolio summary - {TITLE}",
```
**What it does:** Step inside `save()`: `f"Portfolio summary - {TITLE}",`

### Line 591
```text
            f"Date: {datetime.now().isoformat(timespec='seconds')}",
```
**What it does:** Step inside `save()`: `f"Date: {datetime.now().isoformat(timespec='seconds')}",`

### Line 592
```text
            f"Completed: {done}/{total}",
```
**What it does:** Step inside `save()`: `f"Completed: {done}/{total}",`

### Line 593
```text
            "",
```
**What it does:** Step inside `save()`: `"",`

### Line 594
```text
        ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 595
```text
        for i in range(start, end + 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i in range(start, end + 1):`

### Line 596
```text
            flag = "DONE" if st["done"].get(str(i)) else "TODO"
```
**What it does:** Store a value in a variable for later use. `flag = "DONE" if st["done"].get(str(i)) else "TODO"`

### Line 597
```text
            note = st["notes"].get(str(i), "")
```
**What it does:** Store a value in a variable for later use. `note = st["notes"].get(str(i), "")`

### Line 598
```text
            lines.append(f"{flag} Project {i} - {note}")
```
**What it does:** Step inside `save()`: `lines.append(f"{flag} Project {i} - {note}")`

### Line 599
```text
        report.write_text("\n".join(lines), encoding="utf-8")
```
**What it does:** Step inside `save()`: `report.write_text("\n".join(lines), encoding="utf-8")`

### Line 600
```text
        print("Report:", report)
```
**What it does:** Show a message on the screen for the student. `print("Report:", report)`

### Line 601
```text
        print("\n".join(lines))
```
**What it does:** Show a message on the screen for the student. `print("\n".join(lines))`

### Line 602
```text
    else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 603
```text
        print("Bye!")
```
**What it does:** Show a message on the screen for the student. `print("Bye!")`

### Line 604
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 605
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 606
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 607
```text
# Special mini-apps (kind-specific flows) — now with live options
```
**What it does:** Comment for humans: Special mini-apps (kind-specific flows) — now with live options

### Line 608
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 609
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 610
```text
def special(training) -> bool:
```
**What it does:** Run the mini-app that matches this project’s kind from meta.json.

### Line 611
```text
    """Run kind-specific UIs. Return True if this handled the whole run."""
```
**What it does:** One-line documentation string for the next code block.

### Line 612
```text
    k = KIND
```
**What it does:** Store a value in a variable for later use. `k = KIND`

### Line 613
```text
    if k == "portfolio":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "portfolio":`

### Line 614
```text
        run_portfolio()
```
**What it does:** Step inside `special()`: `run_portfolio()`

### Line 615
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 616
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 617
```text
    if k == "game_gesture":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "game_gesture":`

### Line 618
```text
        print("1) Type your move")
```
**What it does:** Show a message on the screen for the student. `print("1) Type your move")`

### Line 619
```text
        print("2) Camera: show rock/paper/scissors hand (classifies vs samples)")
```
**What it does:** Show a message on the screen for the student. `print("2) Camera: show rock/paper/scissors hand (classifies vs samples)")`

### Line 620
```text
        print("3) Quit")
```
**What it does:** Show a message on the screen for the student. `print("3) Quit")`

### Line 621
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 622
```text
        if c == "3":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "3":`

### Line 623
```text
            print("Bye!")
```
**What it does:** Show a message on the screen for the student. `print("Bye!")`

### Line 624
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 625
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 626
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 627
```text
                path = capture_from_camera("Show hand sign — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera("Show hand sign — SPACE=snap")`

### Line 628
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 629
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 630
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 631
```text
            lab, conf, nearest = classify(load_image_features(path), training)
```
**What it does:** Step inside `special()`: `lab, conf, nearest = classify(load_image_features(path), training)`

### Line 632
```text
            print("Detected gesture:", lab, f"({conf:.0%}) nearest={nearest}")
```
**What it does:** Show a message on the screen for the student. `print("Detected gesture:", lab, f"({conf:.0%}) nearest={nearest}")`

### Line 633
```text
            move = lab if lab in LABELS else ask("Could not match. Type rock/paper/scissors: ").lower()
```
**What it does:** Store a value in a variable for later use. `move = lab if lab in LABELS else ask("Could not match. Type rock/paper/scissors: ").lower()`

### Line 634
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 635
```text
            move = ask("Your move rock/paper/scissors: ").lower()
```
**What it does:** Store a value in a variable for later use. `move = ask("Your move rock/paper/scissors: ").lower()`

### Line 636
```text
        move = {"r": "rock", "p": "paper", "s": "scissors"}.get(move, move)
```
**What it does:** Store a value in a variable for later use. `move = {"r": "rock", "p": "paper", "s": "scissors"}.get(move, move)`

### Line 637
```text
        if move not in LABELS:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if move not in LABELS:`

### Line 638
```text
            print("Unknown")
```
**What it does:** Show a message on the screen for the student. `print("Unknown")`

### Line 639
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 640
```text
        ai = random.choice(LABELS)
```
**What it does:** Store a value in a variable for later use. `ai = random.choice(LABELS)`

### Line 641
```text
        print("AI plays:", ai)
```
**What it does:** Show a message on the screen for the student. `print("AI plays:", ai)`

### Line 642
```text
        if move == ai:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if move == ai:`

### Line 643
```text
            print("TIE")
```
**What it does:** Show a message on the screen for the student. `print("TIE")`

### Line 644
```text
        elif (move, ai) in {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")}:
```
**What it does:** Else-if branch: another condition to check. Code: `elif (move, ai) in {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock`

### Line 645
```text
            print("YOU WIN")
```
**What it does:** Show a message on the screen for the student. `print("YOU WIN")`

### Line 646
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 647
```text
            print("AI WINS")
```
**What it does:** Show a message on the screen for the student. `print("AI WINS")`

### Line 648
```text
        print("Kid meaning: classify gesture, then apply game rules.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: classify gesture, then apply game rules.")`

### Line 649
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 650
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 651
```text
    if k == "command_sim":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "command_sim":`

### Line 652
```text
        print("1) Type commands")
```
**What it does:** Show a message on the screen for the student. `print("1) Type commands")`

### Line 653
```text
        print("2) Speak commands (speech-to-text or type fallback)")
```
**What it does:** Show a message on the screen for the student. `print("2) Speak commands (speech-to-text or type fallback)")`

### Line 654
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 655
```text
        x = y = 2
```
**What it does:** Store a value in a variable for later use. `x = y = 2`

### Line 656
```text
        dir_i = 0
```
**What it does:** Store a value in a variable for later use. `dir_i = 0`

### Line 657
```text
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
```
**What it does:** Store a value in a variable for later use. `dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]`

### Line 658
```text
        names = list("NESW")
```
**What it does:** Store a value in a variable for later use. `names = list("NESW")`

### Line 659
```text
        for step in range(5):
```
**What it does:** Loop: repeat the indented block for each item. `for step in range(5):`

### Line 660
```text
            if mode == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if mode == "2":`

### Line 661
```text
                cmd = speech_to_text(3.0).lower()
```
**What it does:** Store a value in a variable for later use. `cmd = speech_to_text(3.0).lower()`

### Line 662
```text
            else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 663
```text
                cmd = ask(f"Step {step+1} command forward/stop/left/right: ").lower()
```
**What it does:** Store a value in a variable for later use. `cmd = ask(f"Step {step+1} command forward/stop/left/right: ").lower()`

### Line 664
```text
            if "left" in cmd:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "left" in cmd:`

### Line 665
```text
                dir_i = (dir_i - 1) % 4
```
**What it does:** Store a value in a variable for later use. `dir_i = (dir_i - 1) % 4`

### Line 666
```text
                action = "left"
```
**What it does:** Store a value in a variable for later use. `action = "left"`

### Line 667
```text
            elif "right" in cmd:
```
**What it does:** Else-if branch: another condition to check. Code: `elif "right" in cmd:`

### Line 668
```text
                dir_i = (dir_i + 1) % 4
```
**What it does:** Store a value in a variable for later use. `dir_i = (dir_i + 1) % 4`

### Line 669
```text
                action = "right"
```
**What it does:** Store a value in a variable for later use. `action = "right"`

### Line 670
```text
            elif "forward" in cmd or "go" in cmd:
```
**What it does:** Else-if branch: another condition to check. Code: `elif "forward" in cmd or "go" in cmd:`

### Line 671
```text
                dx, dy = dirs[dir_i]
```
**What it does:** Step inside `special()`: `dx, dy = dirs[dir_i]`

### Line 672
```text
                x = max(0, min(4, x + dx))
```
**What it does:** Store a value in a variable for later use. `x = max(0, min(4, x + dx))`

### Line 673
```text
                y = max(0, min(4, y + dy))
```
**What it does:** Store a value in a variable for later use. `y = max(0, min(4, y + dy))`

### Line 674
```text
                action = "forward"
```
**What it does:** Store a value in a variable for later use. `action = "forward"`

### Line 675
```text
            else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 676
```text
                action = "stop"
```
**What it does:** Store a value in a variable for later use. `action = "stop"`

### Line 677
```text
            print(
```
**What it does:** Show a message on the screen for the student. `print(`

### Line 678
```text
                f"Car at ({x},{y}) facing {names[dir_i]} | {DEMO_MAP.get(action, action)}"
```
**What it does:** Step inside `special()`: `f"Car at ({x},{y}) facing {names[dir_i]} | {DEMO_MAP.get(action, action)}"`

### Line 679
```text
            )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 680
```text
        print("Kid meaning: commands become robot actions.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: commands become robot actions.")`

### Line 681
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 682
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 683
```text
    if k == "chatbot":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "chatbot":`

### Line 684
```text
        faq = {
```
**What it does:** Store a value in a variable for later use. `faq = {`

### Line 685
```text
            "timing": "School runs 9:00 AM to 3:30 PM on weekdays.",
```
**What it does:** Step inside `special()`: `"timing": "School runs 9:00 AM to 3:30 PM on weekdays.",`

### Line 686
```text
            "exam": "Exams are announced two weeks early on the notice board.",
```
**What it does:** Step inside `special()`: `"exam": "Exams are announced two weeks early on the notice board.",`

### Line 687
```text
            "holiday": "Next holiday list is with the class teacher.",
```
**What it does:** Step inside `special()`: `"holiday": "Next holiday list is with the class teacher.",`

### Line 688
```text
            "contact": "Office phone: 000-123-4567 (demo number).",
```
**What it does:** Step inside `special()`: `"contact": "Office phone: 000-123-4567 (demo number).",`

### Line 689
```text
        }
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 690
```text
        print("1) Type question  2) Speak question")
```
**What it does:** Show a message on the screen for the student. `print("1) Type question  2) Speak question")`

### Line 691
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 692
```text
        q = speech_to_text(4.0).lower() if mode == "2" else ask(
```
**What it does:** Store a value in a variable for later use. `q = speech_to_text(4.0).lower() if mode == "2" else ask(`

### Line 693
```text
            "Ask about timing/exam/holiday/contact: "
```
**What it does:** Step inside `special()`: `"Ask about timing/exam/holiday/contact: "`

### Line 694
```text
        ).lower()
```
**What it does:** Step inside `special()`: `).lower()`

### Line 695
```text
        lab = "timing"
```
**What it does:** Store a value in a variable for later use. `lab = "timing"`

### Line 696
```text
        if any(w in q for w in ["exam", "test"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in q for w in ["exam", "test"]):`

### Line 697
```text
            lab = "exam"
```
**What it does:** Store a value in a variable for later use. `lab = "exam"`

### Line 698
```text
        if any(w in q for w in ["holiday", "leave"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in q for w in ["holiday", "leave"]):`

### Line 699
```text
            lab = "holiday"
```
**What it does:** Store a value in a variable for later use. `lab = "holiday"`

### Line 700
```text
        if any(w in q for w in ["contact", "phone", "call"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in q for w in ["contact", "phone", "call"]):`

### Line 701
```text
            lab = "contact"
```
**What it does:** Store a value in a variable for later use. `lab = "contact"`

### Line 702
```text
        print("Intent:", lab)
```
**What it does:** Show a message on the screen for the student. `print("Intent:", lab)`

### Line 703
```text
        print("Answer:", faq[lab])
```
**What it does:** Show a message on the screen for the student. `print("Answer:", faq[lab])`

### Line 704
```text
        print("Kid meaning: match intent then reply.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: match intent then reply.")`

### Line 705
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 706
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 707
```text
    if k == "translate":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "translate":`

### Line 708
```text
        table = {
```
**What it does:** Store a value in a variable for later use. `table = {`

### Line 709
```text
            "hello": ("hello", "നമസ്കാരം"),
```
**What it does:** Step inside `special()`: `"hello": ("hello", "നമസ്കാരം"),`

### Line 710
```text
            "thank you": ("thank you", "നന്ദി"),
```
**What it does:** Step inside `special()`: `"thank you": ("thank you", "നന്ദി"),`

### Line 711
```text
            "school": ("school", "സ്കൂൾ"),
```
**What it does:** Step inside `special()`: `"school": ("school", "സ്കൂൾ"),`

### Line 712
```text
            "friend": ("friend", "സുഹൃത്ത്"),
```
**What it does:** Step inside `special()`: `"friend": ("friend", "സുഹൃത്ത്"),`

### Line 713
```text
            "water": ("water", "വെള്ളം"),
```
**What it does:** Step inside `special()`: `"water": ("water", "വെള്ളം"),`

### Line 714
```text
        }
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 715
```text
        print("1) Type phrase  2) Speak phrase")
```
**What it does:** Show a message on the screen for the student. `print("1) Type phrase  2) Speak phrase")`

### Line 716
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 717
```text
        text = speech_to_text(3.0).lower() if mode == "2" else ask(
```
**What it does:** Store a value in a variable for later use. `text = speech_to_text(3.0).lower() if mode == "2" else ask(`

### Line 718
```text
            "Type hello/thank you/school/friend/water: "
```
**What it does:** Step inside `special()`: `"Type hello/thank you/school/friend/water: "`

### Line 719
```text
        ).lower()
```
**What it does:** Step inside `special()`: `).lower()`

### Line 720
```text
        key = text if text in table else next((kk for kk in table if kk in text), "")
```
**What it does:** Store a value in a variable for later use. `key = text if text in table else next((kk for kk in table if kk in text), "")`

### Line 721
```text
        if key:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if key:`

### Line 722
```text
            print("English:", table[key][0])
```
**What it does:** Show a message on the screen for the student. `print("English:", table[key][0])`

### Line 723
```text
            print("Malayalam:", table[key][1])
```
**What it does:** Show a message on the screen for the student. `print("Malayalam:", table[key][1])`

### Line 724
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 725
```text
            print("Unknown phrase in demo dictionary")
```
**What it does:** Show a message on the screen for the student. `print("Unknown phrase in demo dictionary")`

### Line 726
```text
        print("Kid meaning: translation maps language patterns.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: translation maps language patterns.")`

### Line 727
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 728
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 729
```text
    if k == "qa":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "qa":`

### Line 730
```text
        kb = (
```
**What it does:** Store a value in a variable for later use. `kb = (`

### Line 731
```text
            "Kerala is a state in India known for backwaters and schools. "
```
**What it does:** Step inside `special()`: `"Kerala is a state in India known for backwaters and schools. "`

### Line 732
```text
            "Artificial intelligence helps computers learn patterns from data. "
```
**What it does:** Step inside `special()`: `"Artificial intelligence helps computers learn patterns from data. "`

### Line 733
```text
            "A model uses features, not human feelings, to make predictions."
```
**What it does:** Step inside `special()`: `"A model uses features, not human feelings, to make predictions."`

### Line 734
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 735
```text
        print(kb)
```
**What it does:** Show a message on the screen for the student. `print(kb)`

### Line 736
```text
        print("1) Type question  2) Speak question")
```
**What it does:** Show a message on the screen for the student. `print("1) Type question  2) Speak question")`

### Line 737
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 738
```text
        q = speech_to_text(4.0).lower() if mode == "2" else ask("Your question: ").lower()
```
**What it does:** Store a value in a variable for later use. `q = speech_to_text(4.0).lower() if mode == "2" else ask("Your question: ").lower()`

### Line 739
```text
        sents = [s.strip() for s in kb.split(".") if s.strip()]
```
**What it does:** Store a value in a variable for later use. `sents = [s.strip() for s in kb.split(".") if s.strip()]`

### Line 740
```text
        best = max(
```
**What it does:** Store a value in a variable for later use. `best = max(`

### Line 741
```text
            sents, key=lambda s: sum(1 for w in q.split() if w and w in s.lower())
```
**What it does:** Step inside `special()`: `sents, key=lambda s: sum(1 for w in q.split() if w and w in s.lower())`

### Line 742
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 743
```text
        print("Answer:", best)
```
**What it does:** Show a message on the screen for the student. `print("Answer:", best)`

### Line 744
```text
        print("Kid meaning: retrieve best matching sentence.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: retrieve best matching sentence.")`

### Line 745
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 746
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 747
```text
    if k == "recommend":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "recommend":`

### Line 748
```text
        movies = [
```
**What it does:** Store a value in a variable for later use. `movies = [`

### Line 749
```text
            ("Space Penguins", {"space", "fun", "kids"}),
```
**What it does:** Step inside `special()`: `("Space Penguins", {"space", "fun", "kids"}),`

### Line 750
```text
            ("Jungle Robot", {"robot", "adventure", "kids"}),
```
**What it does:** Step inside `special()`: `("Jungle Robot", {"robot", "adventure", "kids"}),`

### Line 751
```text
            ("Mystery Train", {"mystery", "adventure"}),
```
**What it does:** Step inside `special()`: `("Mystery Train", {"mystery", "adventure"}),`

### Line 752
```text
            ("Ocean Songs", {"music", "ocean", "calm"}),
```
**What it does:** Step inside `special()`: `("Ocean Songs", {"music", "ocean", "calm"}),`

### Line 753
```text
            ("Code Heroes", {"robot", "school", "fun"}),
```
**What it does:** Step inside `special()`: `("Code Heroes", {"robot", "school", "fun"}),`

### Line 754
```text
        ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 755
```text
        print("Choices:", ", ".join(m for m, _ in movies))
```
**What it does:** Show a message on the screen for the student. `print("Choices:", ", ".join(m for m, _ in movies))`

### Line 756
```text
        liked = [ask("Like 1: "), ask("Like 2: "), ask("Like 3: ")]
```
**What it does:** Store a value in a variable for later use. `liked = [ask("Like 1: "), ask("Like 2: "), ask("Like 3: ")]`

### Line 757
```text
        tags = set()
```
**What it does:** Store a value in a variable for later use. `tags = set()`

### Line 758
```text
        for name, t in movies:
```
**What it does:** Loop: repeat the indented block for each item. `for name, t in movies:`

### Line 759
```text
            if any(
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(`

### Line 760
```text
                L and (L.lower() in name.lower() or name.lower() in L.lower())
```
**What it does:** Step inside `special()`: `L and (L.lower() in name.lower() or name.lower() in L.lower())`

### Line 761
```text
                for L in liked
```
**What it does:** Loop: repeat the indented block for each item. `for L in liked`

### Line 762
```text
            ):
```
**What it does:** Step inside `special()`: `):`

### Line 763
```text
                tags |= t
```
**What it does:** Step inside `special()`: `tags |= t`

### Line 764
```text
        if not tags:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not tags:`

### Line 765
```text
            tags = {"fun", "kids"}
```
**What it does:** Store a value in a variable for later use. `tags = {"fun", "kids"}`

### Line 766
```text
        scored = []
```
**What it does:** Store a value in a variable for later use. `scored = []`

### Line 767
```text
        for name, t in movies:
```
**What it does:** Loop: repeat the indented block for each item. `for name, t in movies:`

### Line 768
```text
            if any(L and L.lower() in name.lower() for L in liked if L):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(L and L.lower() in name.lower() for L in liked if L):`

### Line 769
```text
                continue
```
**What it does:** Skip the rest of this loop body and go to the next item.

### Line 770
```text
            scored.append((len(tags & t), name))
```
**What it does:** Step inside `special()`: `scored.append((len(tags & t), name))`

### Line 771
```text
        scored.sort(reverse=True)
```
**What it does:** Step inside `special()`: `scored.sort(reverse=True)`

### Line 772
```text
        print("Recommendations:")
```
**What it does:** Show a message on the screen for the student. `print("Recommendations:")`

### Line 773
```text
        for sc, name in scored[:3]:
```
**What it does:** Loop: repeat the indented block for each item. `for sc, name in scored[:3]:`

### Line 774
```text
            print(f"- {name} (score {sc})")
```
**What it does:** Show a message on the screen for the student. `print(f"- {name} (score {sc})")`

### Line 775
```text
        print("Kid meaning: similar tags create recommendations.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: similar tags create recommendations.")`

### Line 776
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 777
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 778
```text
    if k == "summarize":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "summarize":`

### Line 779
```text
        print("1) Type / paste text  2) Speak a short paragraph")
```
**What it does:** Show a message on the screen for the student. `print("1) Type / paste text  2) Speak a short paragraph")`

### Line 780
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 781
```text
        text = speech_to_text(8.0) if mode == "2" else ask("Paste one news paragraph: ")
```
**What it does:** Store a value in a variable for later use. `text = speech_to_text(8.0) if mode == "2" else ask("Paste one news paragraph: ")`

### Line 782
```text
        sents = [
```
**What it does:** Store a value in a variable for later use. `sents = [`

### Line 783
```text
            s.strip()
```
**What it does:** Step inside `special()`: `s.strip()`

### Line 784
```text
            for s in text.replace("!", ".").replace("?", ".").split(".")
```
**What it does:** Loop: repeat the indented block for each item. `for s in text.replace("!", ".").replace("?", ".").split(".")`

### Line 785
```text
            if s.strip()
```
**What it does:** Decision: run the next indented block only when this condition is true. `if s.strip()`

### Line 786
```text
        ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 787
```text
        if not sents:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not sents:`

### Line 788
```text
            print("No text")
```
**What it does:** Show a message on the screen for the student. `print("No text")`

### Line 789
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 790
```text
        freq = {}
```
**What it does:** Store a value in a variable for later use. `freq = {}`

### Line 791
```text
        for w in text.lower().split():
```
**What it does:** Loop: repeat the indented block for each item. `for w in text.lower().split():`

### Line 792
```text
            if len(w) > 3:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if len(w) > 3:`

### Line 793
```text
                freq[w] = freq.get(w, 0) + 1
```
**What it does:** Step inside `special()`: `freq[w] = freq.get(w, 0) + 1`

### Line 794
```text
        ranked = sorted(
```
**What it does:** Store a value in a variable for later use. `ranked = sorted(`

### Line 795
```text
            sents,
```
**What it does:** Step inside `special()`: `sents,`

### Line 796
```text
            key=lambda s: sum(freq.get(w, 0) for w in s.lower().split()),
```
**What it does:** Store a value in a variable for later use. `key=lambda s: sum(freq.get(w, 0) for w in s.lower().split()),`

### Line 797
```text
            reverse=True,
```
**What it does:** Store a value in a variable for later use. `reverse=True,`

### Line 798
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 799
```text
        print("Summary:")
```
**What it does:** Show a message on the screen for the student. `print("Summary:")`

### Line 800
```text
        for i, s in enumerate(ranked[:3], 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i, s in enumerate(ranked[:3], 1):`

### Line 801
```text
            print(f"{i}. {s}")
```
**What it does:** Show a message on the screen for the student. `print(f"{i}. {s}")`

### Line 802
```text
        print("Kid meaning: frequent words help pick key sentences.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: frequent words help pick key sentences.")`

### Line 803
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 804
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 805
```text
    if k == "writing":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "writing":`

### Line 806
```text
        print("1) Type sentence  2) Speak sentence")
```
**What it does:** Show a message on the screen for the student. `print("1) Type sentence  2) Speak sentence")`

### Line 807
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 808
```text
        text = speech_to_text(5.0) if mode == "2" else ask("Type a sentence: ")
```
**What it does:** Store a value in a variable for later use. `text = speech_to_text(5.0) if mode == "2" else ask("Type a sentence: ")`

### Line 809
```text
        fixes = []
```
**What it does:** Store a value in a variable for later use. `fixes = []`

### Line 810
```text
        if text and text[0].islower():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if text and text[0].islower():`

### Line 811
```text
            fixes.append("Start with a capital letter.")
```
**What it does:** Step inside `special()`: `fixes.append("Start with a capital letter.")`

### Line 812
```text
        if text and text[-1] not in ".?!":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if text and text[-1] not in ".?!":`

### Line 813
```text
            fixes.append("Add ending punctuation.")
```
**What it does:** Step inside `special()`: `fixes.append("Add ending punctuation.")`

### Line 814
```text
        for bad, good in {"teh": "the", "recieve": "receive", "seperate": "separate"}.items():
```
**What it does:** Loop: repeat the indented block for each item. `for bad, good in {"teh": "the", "recieve": "receive", "seperate": "separate"}.items():`

### Line 815
```text
            if bad in text.lower():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if bad in text.lower():`

### Line 816
```text
                fixes.append(f"Spelling: {bad} -> {good}")
```
**What it does:** Step inside `special()`: `fixes.append(f"Spelling: {bad} -> {good}")`

### Line 817
```text
        if fixes:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if fixes:`

### Line 818
```text
            print("Needs fixes:")
```
**What it does:** Show a message on the screen for the student. `print("Needs fixes:")`

### Line 819
```text
            for f in fixes:
```
**What it does:** Loop: repeat the indented block for each item. `for f in fixes:`

### Line 820
```text
                print("-", f)
```
**What it does:** Show a message on the screen for the student. `print("-", f)`

### Line 821
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 822
```text
            print("Looks good!")
```
**What it does:** Show a message on the screen for the student. `print("Looks good!")`

### Line 823
```text
        print("Kid meaning: language tools check patterns.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: language tools check patterns.")`

### Line 824
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 825
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 826
```text
    if k == "assistant":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "assistant":`

### Line 827
```text
        print("Wake word demo: start with hey buddy")
```
**What it does:** Show a message on the screen for the student. `print("Wake word demo: start with hey buddy")`

### Line 828
```text
        print("1) Type  2) Speak")
```
**What it does:** Show a message on the screen for the student. `print("1) Type  2) Speak")`

### Line 829
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 830
```text
        line = speech_to_text(4.0).lower() if mode == "2" else ask("> ").lower()
```
**What it does:** Store a value in a variable for later use. `line = speech_to_text(4.0).lower() if mode == "2" else ask("> ").lower()`

### Line 831
```text
        if not line.startswith("hey buddy"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not line.startswith("hey buddy"):`

### Line 832
```text
            # Allow spoken form without exact wake if they said buddy/time/joke
```
**What it does:** Comment for humans: Allow spoken form without exact wake if they said buddy/time/joke

### Line 833
```text
            if "buddy" in line or line.startswith("hey"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "buddy" in line or line.startswith("hey"):`

### Line 834
```text
                pass
```
**What it does:** Do nothing placeholder (keeps syntax valid).

### Line 835
```text
            else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 836
```text
                print("Say: hey buddy ...")
```
**What it does:** Show a message on the screen for the student. `print("Say: hey buddy ...")`

### Line 837
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 838
```text
        cmd = line.replace("hey buddy", "", 1).strip()
```
**What it does:** Store a value in a variable for later use. `cmd = line.replace("hey buddy", "", 1).strip()`

### Line 839
```text
        if "time" in cmd:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "time" in cmd:`

### Line 840
```text
            print("Time:", datetime.now().strftime("%H:%M"))
```
**What it does:** Show a message on the screen for the student. `print("Time:", datetime.now().strftime("%H:%M"))`

### Line 841
```text
        elif "joke" in cmd:
```
**What it does:** Else-if branch: another condition to check. Code: `elif "joke" in cmd:`

### Line 842
```text
            print("Why did the robot go to school? To improve its data-tude!")
```
**What it does:** Show a message on the screen for the student. `print("Why did the robot go to school? To improve its data-tude!")`

### Line 843
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 844
```text
            print("Try: hey buddy time / hey buddy joke")
```
**What it does:** Show a message on the screen for the student. `print("Try: hey buddy time / hey buddy joke")`

### Line 845
```text
        print("Kid meaning: wake word opens command listening.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: wake word opens command listening.")`

### Line 846
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 847
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 848
```text
    if k == "notepad":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "notepad":`

### Line 849
```text
        print("1) Type spoken-like words  2) Live speech-to-text")
```
**What it does:** Show a message on the screen for the student. `print("1) Type spoken-like words  2) Live speech-to-text")`

### Line 850
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 851
```text
        if mode == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if mode == "2":`

### Line 852
```text
            raw = speech_to_text(6.0)
```
**What it does:** Store a value in a variable for later use. `raw = speech_to_text(6.0)`

### Line 853
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 854
```text
            raw = ask("Type spoken-like words (use period/comma): ")
```
**What it does:** Store a value in a variable for later use. `raw = ask("Type spoken-like words (use period/comma): ")`

### Line 855
```text
        text = raw.replace(" period", ".").replace(" comma", ",")
```
**What it does:** Store a value in a variable for later use. `text = raw.replace(" period", ".").replace(" comma", ",")`

### Line 856
```text
        if text:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if text:`

### Line 857
```text
            text = text[0].upper() + text[1:]
```
**What it does:** Store a value in a variable for later use. `text = text[0].upper() + text[1:]`

### Line 858
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 859
```text
        path = OUT / "notes.txt"
```
**What it does:** Store a value in a variable for later use. `path = OUT / "notes.txt"`

### Line 860
```text
        with path.open("a", encoding="utf-8") as f:
```
**What it does:** Open a resource (file/mic) safely and close it automatically. `with path.open("a", encoding="utf-8") as f:`

### Line 861
```text
            f.write(text + "\n")
```
**What it does:** Step inside `special()`: `f.write(text + "\n")`

### Line 862
```text
        print("Saved", path)
```
**What it does:** Show a message on the screen for the student. `print("Saved", path)`

### Line 863
```text
        print(text)
```
**What it does:** Show a message on the screen for the student. `print(text)`

### Line 864
```text
        print("Kid meaning: speech-like words become notes.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: speech-like words become notes.")`

### Line 865
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 866
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 867
```text
    if k == "dashboard":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "dashboard":`

### Line 868
```text
        samples = [
```
**What it does:** Store a value in a variable for later use. `samples = [`

### Line 869
```text
            "I love this product",
```
**What it does:** Step inside `special()`: `"I love this product",`

### Line 870
```text
            "worst quality ever",
```
**What it does:** Step inside `special()`: `"worst quality ever",`

### Line 871
```text
            "amazing and great",
```
**What it does:** Step inside `special()`: `"amazing and great",`

### Line 872
```text
            "bad and broken",
```
**What it does:** Step inside `special()`: `"bad and broken",`

### Line 873
```text
            "happy with the item",
```
**What it does:** Step inside `special()`: `"happy with the item",`

### Line 874
```text
            "terrible service",
```
**What it does:** Step inside `special()`: `"terrible service",`

### Line 875
```text
        ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 876
```text
        train = [
```
**What it does:** Store a value in a variable for later use. `train = [`

### Line 877
```text
            ("positive", text_features("love great amazing happy good"), Path("p")),
```
**What it does:** Step inside `special()`: `("positive", text_features("love great amazing happy good"), Path("p")),`

### Line 878
```text
            ("negative", text_features("bad worst terrible broken hate"), Path("n")),
```
**What it does:** Step inside `special()`: `("negative", text_features("bad worst terrible broken hate"), Path("n")),`

### Line 879
```text
        ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 880
```text
        pos = neg = 0
```
**What it does:** Store a value in a variable for later use. `pos = neg = 0`

### Line 881
```text
        for s in samples:
```
**What it does:** Loop: repeat the indented block for each item. `for s in samples:`

### Line 882
```text
            lab, _, _ = classify(text_features(s), train)
```
**What it does:** Step inside `special()`: `lab, _, _ = classify(text_features(s), train)`

### Line 883
```text
            if lab == "positive":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if lab == "positive":`

### Line 884
```text
                pos += 1
```
**What it does:** Step inside `special()`: `pos += 1`

### Line 885
```text
            else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 886
```text
                neg += 1
```
**What it does:** Step inside `special()`: `neg += 1`

### Line 887
```text
        print("positive |", "#" * pos, pos)
```
**What it does:** Show a message on the screen for the student. `print("positive |", "#" * pos, pos)`

### Line 888
```text
        print("negative |", "#" * neg, neg)
```
**What it does:** Show a message on the screen for the student. `print("negative |", "#" * neg, neg)`

### Line 889
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 890
```text
        (OUT / "dashboard.txt").write_text(
```
**What it does:** Step inside `special()`: `(OUT / "dashboard.txt").write_text(`

### Line 891
```text
            f"positive={pos}\nnegative={neg}\n", encoding="utf-8"
```
**What it does:** Step inside `special()`: `f"positive={pos}\nnegative={neg}\n", encoding="utf-8"`

### Line 892
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 893
```text
        print("Kid meaning: classify text, then chart counts.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: classify text, then chart counts.")`

### Line 894
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 895
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 896
```text
    if k == "gen_image":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "gen_image":`

### Line 897
```text
        if Image is None:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if Image is None:`

### Line 898
```text
            print("Pillow missing — pip install Pillow")
```
**What it does:** Show a message on the screen for the student. `print("Pillow missing — pip install Pillow")`

### Line 899
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 900
```text
        prompt = ask("Describe scene (robot tree moon car sun): ").lower()
```
**What it does:** Store a value in a variable for later use. `prompt = ask("Describe scene (robot tree moon car sun): ").lower()`

### Line 901
```text
        img = Image.new("RGB", (256, 256), (20, 20, 40))
```
**What it does:** Store a value in a variable for later use. `img = Image.new("RGB", (256, 256), (20, 20, 40))`

### Line 902
```text
        d = ImageDraw.Draw(img)
```
**What it does:** Store a value in a variable for later use. `d = ImageDraw.Draw(img)`

### Line 903
```text
        if "sun" in prompt or "day" in prompt:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "sun" in prompt or "day" in prompt:`

### Line 904
```text
            img.paste((135, 206, 235), [0, 0, 256, 256])
```
**What it does:** Step inside `special()`: `img.paste((135, 206, 235), [0, 0, 256, 256])`

### Line 905
```text
            d = ImageDraw.Draw(img)
```
**What it does:** Store a value in a variable for later use. `d = ImageDraw.Draw(img)`

### Line 906
```text
            d.ellipse((180, 20, 230, 70), fill=(255, 220, 50))
```
**What it does:** Step inside `special()`: `d.ellipse((180, 20, 230, 70), fill=(255, 220, 50))`

### Line 907
```text
        if "moon" in prompt or "night" in prompt:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "moon" in prompt or "night" in prompt:`

### Line 908
```text
            d.ellipse((180, 20, 230, 70), fill=(230, 230, 250))
```
**What it does:** Step inside `special()`: `d.ellipse((180, 20, 230, 70), fill=(230, 230, 250))`

### Line 909
```text
        if "tree" in prompt:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "tree" in prompt:`

### Line 910
```text
            d.rectangle((50, 140, 70, 220), fill=(120, 70, 20))
```
**What it does:** Step inside `special()`: `d.rectangle((50, 140, 70, 220), fill=(120, 70, 20))`

### Line 911
```text
            d.ellipse((30, 90, 90, 160), fill=(30, 150, 50))
```
**What it does:** Step inside `special()`: `d.ellipse((30, 90, 90, 160), fill=(30, 150, 50))`

### Line 912
```text
        if "robot" in prompt:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "robot" in prompt:`

### Line 913
```text
            d.rectangle((140, 120, 200, 200), fill=(160, 160, 180))
```
**What it does:** Step inside `special()`: `d.rectangle((140, 120, 200, 200), fill=(160, 160, 180))`

### Line 914
```text
        if "car" in prompt:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if "car" in prompt:`

### Line 915
```text
            d.rectangle((40, 180, 130, 210), fill=(200, 40, 40))
```
**What it does:** Step inside `special()`: `d.rectangle((40, 180, 130, 210), fill=(200, 40, 40))`

### Line 916
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 917
```text
        path = OUT / "generated.png"
```
**What it does:** Store a value in a variable for later use. `path = OUT / "generated.png"`

### Line 918
```text
        img.save(path)
```
**What it does:** Step inside `special()`: `img.save(path)`

### Line 919
```text
        print("Generated:", path)
```
**What it does:** Show a message on the screen for the student. `print("Generated:", path)`

### Line 920
```text
        print("Kid meaning: a prompt guides generated shapes.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: a prompt guides generated shapes.")`

### Line 921
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 922
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 923
```text
    if k == "prompt_arena":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "prompt_arena":`

### Line 924
```text
        print("1) Type prompt  2) Speak prompt")
```
**What it does:** Show a message on the screen for the student. `print("1) Type prompt  2) Speak prompt")`

### Line 925
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 926
```text
        prompt = speech_to_text(6.0) if mode == "2" else ask("Enter a prompt: ")
```
**What it does:** Store a value in a variable for later use. `prompt = speech_to_text(6.0) if mode == "2" else ask("Enter a prompt: ")`

### Line 927
```text
        score = 0
```
**What it does:** Store a value in a variable for later use. `score = 0`

### Line 928
```text
        tips = []
```
**What it does:** Store a value in a variable for later use. `tips = []`

### Line 929
```text
        if len(prompt.split()) >= 8:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if len(prompt.split()) >= 8:`

### Line 930
```text
            score += 1
```
**What it does:** Step inside `special()`: `score += 1`

### Line 931
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 932
```text
            tips.append("Add more detail.")
```
**What it does:** Step inside `special()`: `tips.append("Add more detail.")`

### Line 933
```text
        if any(w in prompt.lower() for w in ["you are", "act as", "role"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in prompt.lower() for w in ["you are", "act as", "role"]):`

### Line 934
```text
            score += 1
```
**What it does:** Step inside `special()`: `score += 1`

### Line 935
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 936
```text
            tips.append("Add a role.")
```
**What it does:** Step inside `special()`: `tips.append("Add a role.")`

### Line 937
```text
        if any(w in prompt.lower() for w in ["don't", "do not", "avoid", "without"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in prompt.lower() for w in ["don't", "do not", "avoid", "without"]):`

### Line 938
```text
            score += 1
```
**What it does:** Step inside `special()`: `score += 1`

### Line 939
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 940
```text
            tips.append("Add what to avoid.")
```
**What it does:** Step inside `special()`: `tips.append("Add what to avoid.")`

### Line 941
```text
        if any(w in prompt.lower() for w in ["steps", "list", "format", "json", "bullet"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in prompt.lower() for w in ["steps", "list", "format", "json", "bullet"]):`

### Line 942
```text
            score += 1
```
**What it does:** Step inside `special()`: `score += 1`

### Line 943
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 944
```text
            tips.append("Ask for output format.")
```
**What it does:** Step inside `special()`: `tips.append("Ask for output format.")`

### Line 945
```text
        print("Score:", score, "/ 4 =>", "strong" if score >= 3 else "weak")
```
**What it does:** Show a message on the screen for the student. `print("Score:", score, "/ 4 =>", "strong" if score >= 3 else "weak")`

### Line 946
```text
        for t in tips:
```
**What it does:** Loop: repeat the indented block for each item. `for t in tips:`

### Line 947
```text
            print("-", t)
```
**What it does:** Show a message on the screen for the student. `print("-", t)`

### Line 948
```text
        print("Kid meaning: better prompts give better AI results.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: better prompts give better AI results.")`

### Line 949
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 950
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 951
```text
    if k == "comic":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "comic":`

### Line 952
```text
        idea = ask("Story idea: ")
```
**What it does:** Store a value in a variable for later use. `idea = ask("Story idea: ")`

### Line 953
```text
        hero = ask("Hero name: ")
```
**What it does:** Store a value in a variable for later use. `hero = ask("Hero name: ")`

### Line 954
```text
        print("Panel 1:", f"{hero} finds a problem about {idea}.")
```
**What it does:** Show a message on the screen for the student. `print("Panel 1:", f"{hero} finds a problem about {idea}.")`

### Line 955
```text
        print("Panel 2:", f"{hero} tries an AI idea.")
```
**What it does:** Show a message on the screen for the student. `print("Panel 2:", f"{hero} tries an AI idea.")`

### Line 956
```text
        print("Panel 3:", f"{hero} helps everyone.")
```
**What it does:** Show a message on the screen for the student. `print("Panel 3:", f"{hero} helps everyone.")`

### Line 957
```text
        print("Kid meaning: one idea expands into panels.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: one idea expands into panels.")`

### Line 958
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 959
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 960
```text
    if k == "story":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "story":`

### Line 961
```text
        print("You wake in a school lab. A robot waves.")
```
**What it does:** Show a message on the screen for the student. `print("You wake in a school lab. A robot waves.")`

### Line 962
```text
        c1 = ask("(a) talk to robot (b) open box: ").lower()
```
**What it does:** Store a value in a variable for later use. `c1 = ask("(a) talk to robot (b) open box: ").lower()`

### Line 963
```text
        if c1.startswith("a"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c1.startswith("a"):`

### Line 964
```text
            c2 = ask("(a) water helper (b) homework helper: ").lower()
```
**What it does:** Store a value in a variable for later use. `c2 = ask("(a) water helper (b) homework helper: ").lower()`

### Line 965
```text
            end = (
```
**What it does:** Store a value in a variable for later use. `end = (`

### Line 966
```text
                "build a clean-water alert"
```
**What it does:** Step inside `special()`: `"build a clean-water alert"`

### Line 967
```text
                if c2.startswith("a")
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c2.startswith("a")`

### Line 968
```text
                else "build a study coach"
```
**What it does:** Step inside `special()`: `else "build a study coach"`

### Line 969
```text
            )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 970
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 971
```text
            c2 = ask("(a) follow map (b) call friends: ").lower()
```
**What it does:** Store a value in a variable for later use. `c2 = ask("(a) follow map (b) call friends: ").lower()`

### Line 972
```text
            end = (
```
**What it does:** Store a value in a variable for later use. `end = (`

### Line 973
```text
                "find a secret eco garden"
```
**What it does:** Step inside `special()`: `"find a secret eco garden"`

### Line 974
```text
                if c2.startswith("a")
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c2.startswith("a")`

### Line 975
```text
                else "solve it as a team"
```
**What it does:** Step inside `special()`: `else "solve it as a team"`

### Line 976
```text
            )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 977
```text
        print("Ending: you", end)
```
**What it does:** Show a message on the screen for the student. `print("Ending: you", end)`

### Line 978
```text
        print("Kid meaning: branch choices change story paths.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: branch choices change story paths.")`

### Line 979
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 980
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 981
```text
    if k == "logo":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "logo":`

### Line 982
```text
        brand = ask("Brand name: ")
```
**What it does:** Store a value in a variable for later use. `brand = ask("Brand name: ")`

### Line 983
```text
        vibe = ask("Vibe eco/fast/fun/smart: ").lower()
```
**What it does:** Store a value in a variable for later use. `vibe = ask("Vibe eco/fast/fun/smart: ").lower()`

### Line 984
```text
        styles = {
```
**What it does:** Store a value in a variable for later use. `styles = {`

### Line 985
```text
            "eco": [f"[~{brand}~]", f"({brand})"],
```
**What it does:** Step inside `special()`: `"eco": [f"[~{brand}~]", f"({brand})"],`

### Line 986
```text
            "fast": [f">>{brand}", f"{brand}>>"],
```
**What it does:** Step inside `special()`: `"fast": [f">>{brand}", f"{brand}>>"],`

### Line 987
```text
            "fun": [f"*{brand}*", f"^{brand}^"],
```
**What it does:** Step inside `special()`: `"fun": [f"*{brand}*", f"^{brand}^"],`

### Line 988
```text
            "smart": [f"[#{brand}]", f"AI:{brand}"],
```
**What it does:** Step inside `special()`: `"smart": [f"[#{brand}]", f"AI:{brand}"],`

### Line 989
```text
        }
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 990
```text
        for i, o in enumerate(styles.get(vibe, styles["smart"]), 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i, o in enumerate(styles.get(vibe, styles["smart"]), 1):`

### Line 991
```text
            print(i, o)
```
**What it does:** Show a message on the screen for the student. `print(i, o)`

### Line 992
```text
        print("Kid meaning: style words create design variations.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: style words create design variations.")`

### Line 993
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 994
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 995
```text
    if k == "persona_chat":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "persona_chat":`

### Line 996
```text
        who = ask("Persona gandhi/lincoln/tesla: ").lower()
```
**What it does:** Store a value in a variable for later use. `who = ask("Persona gandhi/lincoln/tesla: ").lower()`

### Line 997
```text
        if who not in LABELS:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if who not in LABELS:`

### Line 998
```text
            who = LABELS[0] if LABELS else "gandhi"
```
**What it does:** Store a value in a variable for later use. `who = LABELS[0] if LABELS else "gandhi"`

### Line 999
```text
        print("1) Type question  2) Speak question")
```
**What it does:** Show a message on the screen for the student. `print("1) Type question  2) Speak question")`

### Line 1000
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1001
```text
        q = speech_to_text(5.0) if mode == "2" else ask("Your question: ")
```
**What it does:** Store a value in a variable for later use. `q = speech_to_text(5.0) if mode == "2" else ask("Your question: ")`

### Line 1002
```text
        style = {
```
**What it does:** Store a value in a variable for later use. `style = {`

### Line 1003
```text
            "gandhi": "with peace and simple living",
```
**What it does:** Step inside `special()`: `"gandhi": "with peace and simple living",`

### Line 1004
```text
            "lincoln": "with honesty and careful words",
```
**What it does:** Step inside `special()`: `"lincoln": "with honesty and careful words",`

### Line 1005
```text
            "tesla": "with invention and electricity curiosity",
```
**What it does:** Step inside `special()`: `"tesla": "with invention and electricity curiosity",`

### Line 1006
```text
        }.get(who, "with kindness")
```
**What it does:** Step inside `special()`: `}.get(who, "with kindness")`

### Line 1007
```text
        print(
```
**What it does:** Show a message on the screen for the student. `print(`

### Line 1008
```text
            f"{who.title()}: Let us think {style} about '{q}'. Learning and service matter most."
```
**What it does:** Step inside `special()`: `f"{who.title()}: Let us think {style} about '{q}'. Learning and service matter most."`

### Line 1009
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1010
```text
        print("Kid meaning: persona prompts change reply style.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: persona prompts change reply style.")`

### Line 1011
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1012
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1013
```text
    if k == "music_gen":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "music_gen":`

### Line 1014
```text
        mood = ask("Mood happy/calm/thrilling: ").lower()
```
**What it does:** Store a value in a variable for later use. `mood = ask("Mood happy/calm/thrilling: ").lower()`

### Line 1015
```text
        if mood not in LABELS:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if mood not in LABELS:`

### Line 1016
```text
            mood = LABELS[0] if LABELS else "happy"
```
**What it does:** Store a value in a variable for later use. `mood = LABELS[0] if LABELS else "happy"`

### Line 1017
```text
        scale = {
```
**What it does:** Store a value in a variable for later use. `scale = {`

### Line 1018
```text
            "happy": ["C", "D", "E", "G", "A"],
```
**What it does:** Step inside `special()`: `"happy": ["C", "D", "E", "G", "A"],`

### Line 1019
```text
            "calm": ["C", "E", "F", "A"],
```
**What it does:** Step inside `special()`: `"calm": ["C", "E", "F", "A"],`

### Line 1020
```text
            "thrilling": ["D", "F", "G", "B"],
```
**What it does:** Step inside `special()`: `"thrilling": ["D", "F", "G", "B"],`

### Line 1021
```text
        }.get(mood, ["C", "E", "G"])
```
**What it does:** Step inside `special()`: `}.get(mood, ["C", "E", "G"])`

### Line 1022
```text
        notes = [random.choice(scale) for _ in range(8)]
```
**What it does:** Store a value in a variable for later use. `notes = [random.choice(scale) for _ in range(8)]`

### Line 1023
```text
        print("Melody:", " - ".join(notes))
```
**What it does:** Show a message on the screen for the student. `print("Melody:", " - ".join(notes))`

### Line 1024
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 1025
```text
        (OUT / "melody.txt").write_text(" ".join(notes), encoding="utf-8")
```
**What it does:** Step inside `special()`: `(OUT / "melody.txt").write_text(" ".join(notes), encoding="utf-8")`

### Line 1026
```text
        print("Kid meaning: mood rules choose note patterns.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: mood rules choose note patterns.")`

### Line 1027
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1028
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1029
```text
    if k == "codegen":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "codegen":`

### Line 1030
```text
        idea = ask("Tiny game idea: ")
```
**What it does:** Store a value in a variable for later use. `idea = ask("Tiny game idea: ")`

### Line 1031
```text
        code = (
```
**What it does:** Store a value in a variable for later use. `code = (`

### Line 1032
```text
            f"# Starter for: {idea}\n"
```
**What it does:** Step inside `special()`: `f"# Starter for: {idea}\n"`

### Line 1033
```text
            "print('Welcome')\n"
```
**What it does:** Step inside `special()`: `"print('Welcome')\n"`

### Line 1034
```text
            "score = 0\n"
```
**What it does:** Step inside `special()`: `"score = 0\n"`

### Line 1035
```text
            "if input('Type go: ').lower() == 'go':\n"
```
**What it does:** Step inside `special()`: `"if input('Type go: ').lower() == 'go':\n"`

### Line 1036
```text
            "    score += 1\n"
```
**What it does:** Step inside `special()`: `"    score += 1\n"`

### Line 1037
```text
            "print('Score', score)\n"
```
**What it does:** Step inside `special()`: `"print('Score', score)\n"`

### Line 1038
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1039
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 1040
```text
        path = OUT / "starter_game.py"
```
**What it does:** Store a value in a variable for later use. `path = OUT / "starter_game.py"`

### Line 1041
```text
        path.write_text(code, encoding="utf-8")
```
**What it does:** Step inside `special()`: `path.write_text(code, encoding="utf-8")`

### Line 1042
```text
        print(code)
```
**What it does:** Show a message on the screen for the student. `print(code)`

### Line 1043
```text
        print("Saved", path)
```
**What it does:** Show a message on the screen for the student. `print("Saved", path)`

### Line 1044
```text
        print("Kid meaning: plain words can draft starter code.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: plain words can draft starter code.")`

### Line 1045
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1046
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1047
```text
    if k == "tutor":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "tutor":`

### Line 1048
```text
        print("1) Type homework question  2) Speak question")
```
**What it does:** Show a message on the screen for the student. `print("1) Type homework question  2) Speak question")`

### Line 1049
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1050
```text
        q = speech_to_text(5.0) if mode == "2" else ask("Homework question: ")
```
**What it does:** Store a value in a variable for later use. `q = speech_to_text(5.0) if mode == "2" else ask("Homework question: ")`

### Line 1051
```text
        print("Step 1: Read carefully ->", q)
```
**What it does:** Show a message on the screen for the student. `print("Step 1: Read carefully ->", q)`

### Line 1052
```text
        print("Step 2: Mark numbers and key words.")
```
**What it does:** Show a message on the screen for the student. `print("Step 2: Mark numbers and key words.")`

### Line 1053
```text
        print("Step 3: Choose a method.")
```
**What it does:** Show a message on the screen for the student. `print("Step 3: Choose a method.")`

### Line 1054
```text
        print("Step 4: Solve slowly.")
```
**What it does:** Show a message on the screen for the student. `print("Step 4: Solve slowly.")`

### Line 1055
```text
        print("Step 5: Check if the answer makes sense.")
```
**What it does:** Show a message on the screen for the student. `print("Step 5: Check if the answer makes sense.")`

### Line 1056
```text
        print("Guardrail: ask a teacher if still stuck.")
```
**What it does:** Show a message on the screen for the student. `print("Guardrail: ask a teacher if still stuck.")`

### Line 1057
```text
        print("Kid meaning: tutors teach steps with safety guardrails.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: tutors teach steps with safety guardrails.")`

### Line 1058
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1059
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1060
```text
    if k == "rl_grid":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "rl_grid":`

### Line 1061
```text
        grid = [list("S..."), list(".X.."), list("..X."), list("...G")]
```
**What it does:** Store a value in a variable for later use. `grid = [list("S..."), list(".X.."), list("..X."), list("...G")]`

### Line 1062
```text
        x = y = 0
```
**What it does:** Store a value in a variable for later use. `x = y = 0`

### Line 1063
```text
        path = [(0, 0)]
```
**What it does:** Store a value in a variable for later use. `path = [(0, 0)]`

### Line 1064
```text
        for _ in range(20):
```
**What it does:** Loop: repeat the indented block for each item. `for _ in range(20):`

### Line 1065
```text
            if grid[y][x] == "G":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if grid[y][x] == "G":`

### Line 1066
```text
                break
```
**What it does:** Leave the nearest loop immediately.

### Line 1067
```text
            options = []
```
**What it does:** Store a value in a variable for later use. `options = []`

### Line 1068
```text
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
```
**What it does:** Loop: repeat the indented block for each item. `for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:`

### Line 1069
```text
                nx, ny = x + dx, y + dy
```
**What it does:** Step inside `special()`: `nx, ny = x + dx, y + dy`

### Line 1070
```text
                if 0 <= nx < 4 and 0 <= ny < 4 and grid[ny][nx] != "X":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if 0 <= nx < 4 and 0 <= ny < 4 and grid[ny][nx] != "X":`

### Line 1071
```text
                    options.append((abs(3 - nx) + abs(3 - ny), nx, ny))
```
**What it does:** Step inside `special()`: `options.append((abs(3 - nx) + abs(3 - ny), nx, ny))`

### Line 1072
```text
            if not options:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not options:`

### Line 1073
```text
                break
```
**What it does:** Leave the nearest loop immediately.

### Line 1074
```text
            options.sort()
```
**What it does:** Step inside `special()`: `options.sort()`

### Line 1075
```text
            _, x, y = options[0]
```
**What it does:** Step inside `special()`: `_, x, y = options[0]`

### Line 1076
```text
            path.append((x, y))
```
**What it does:** Step inside `special()`: `path.append((x, y))`

### Line 1077
```text
        print("Path:", path)
```
**What it does:** Show a message on the screen for the student. `print("Path:", path)`

### Line 1078
```text
        for row in grid:
```
**What it does:** Loop: repeat the indented block for each item. `for row in grid:`

### Line 1079
```text
            print("".join(row))
```
**What it does:** Show a message on the screen for the student. `print("".join(row))`

### Line 1080
```text
        print("Kid meaning: agent prefers moves closer to goal and avoids obstacles.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: agent prefers moves closer to goal and avoids obstacles.")`

### Line 1081
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1082
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1083
```text
    if k == "smart_home":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "smart_home":`

### Line 1084
```text
        occ = ask("Anyone home? yes/no: ").lower() in {"yes", "y"}
```
**What it does:** Store a value in a variable for later use. `occ = ask("Anyone home? yes/no: ").lower() in {"yes", "y"}`

### Line 1085
```text
        temp = float(ask("Outdoor temp C: ") or "30")
```
**What it does:** Store a value in a variable for later use. `temp = float(ask("Outdoor temp C: ") or "30")`

### Line 1086
```text
        day = ask("Daylight? yes/no: ").lower() in {"yes", "y"}
```
**What it does:** Store a value in a variable for later use. `day = ask("Daylight? yes/no: ").lower() in {"yes", "y"}`

### Line 1087
```text
        lights = "OFF" if day or not occ else "ON"
```
**What it does:** Store a value in a variable for later use. `lights = "OFF" if day or not occ else "ON"`

### Line 1088
```text
        ac = "OFF eco" if not occ else ("ON cool" if temp >= 28 else "OFF")
```
**What it does:** Store a value in a variable for later use. `ac = "OFF eco" if not occ else ("ON cool" if temp >= 28 else "OFF")`

### Line 1089
```text
        print("Lights:", lights)
```
**What it does:** Show a message on the screen for the student. `print("Lights:", lights)`

### Line 1090
```text
        print("AC:", ac)
```
**What it does:** Show a message on the screen for the student. `print("AC:", ac)`

### Line 1091
```text
        print("Kid meaning: sensors + rules make eco automation.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: sensors + rules make eco automation.")`

### Line 1092
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1093
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1094
```text
    if k == "multi_agent":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "multi_agent":`

### Line 1095
```text
        ns = int(ask("Cars North-South 0-10: ") or "3")
```
**What it does:** Store a value in a variable for later use. `ns = int(ask("Cars North-South 0-10: ") or "3")`

### Line 1096
```text
        ew = int(ask("Cars East-West 0-10: ") or "5")
```
**What it does:** Store a value in a variable for later use. `ew = int(ask("Cars East-West 0-10: ") or "5")`

### Line 1097
```text
        plan = (
```
**What it does:** Store a value in a variable for later use. `plan = (`

### Line 1098
```text
            "NS green longer"
```
**What it does:** Step inside `special()`: `"NS green longer"`

### Line 1099
```text
            if ns > ew
```
**What it does:** Decision: run the next indented block only when this condition is true. `if ns > ew`

### Line 1100
```text
            else ("EW green longer" if ew > ns else "Equal turns")
```
**What it does:** Step inside `special()`: `else ("EW green longer" if ew > ns else "Equal turns")`

### Line 1101
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1102
```text
        print("Agents agree:", plan)
```
**What it does:** Show a message on the screen for the student. `print("Agents agree:", plan)`

### Line 1103
```text
        print("Kid meaning: multi-agent systems coordinate.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: multi-agent systems coordinate.")`

### Line 1104
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1105
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1106
```text
    if k == "health":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "health":`

### Line 1107
```text
        print("Educational only. Not medical advice.")
```
**What it does:** Show a message on the screen for the student. `print("Educational only. Not medical advice.")`

### Line 1108
```text
        print("1) Type symptoms  2) Speak symptoms")
```
**What it does:** Show a message on the screen for the student. `print("1) Type symptoms  2) Speak symptoms")`

### Line 1109
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1110
```text
        text = speech_to_text(5.0).lower() if mode == "2" else ask("Symptoms: ").lower()
```
**What it does:** Store a value in a variable for later use. `text = speech_to_text(5.0).lower() if mode == "2" else ask("Symptoms: ").lower()`

### Line 1111
```text
        lab = "unknown"
```
**What it does:** Store a value in a variable for later use. `lab = "unknown"`

### Line 1112
```text
        if any(w in text for w in ["sneeze", "cough", "cold", "fever"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["sneeze", "cough", "cold", "fever"]):`

### Line 1113
```text
            lab = "cold"
```
**What it does:** Store a value in a variable for later use. `lab = "cold"`

### Line 1114
```text
        if any(w in text for w in ["itchy", "pollen", "allergy"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["itchy", "pollen", "allergy"]):`

### Line 1115
```text
            lab = "allergy"
```
**What it does:** Store a value in a variable for later use. `lab = "allergy"`

### Line 1116
```text
        if any(w in text for w in ["stomach", "vomit", "nausea"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["stomach", "vomit", "nausea"]):`

### Line 1117
```text
            lab = "stomach"
```
**What it does:** Store a value in a variable for later use. `lab = "stomach"`

### Line 1118
```text
        if any(w in text for w in ["rash", "skin"]):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["rash", "skin"]):`

### Line 1119
```text
            lab = "skin"
```
**What it does:** Store a value in a variable for later use. `lab = "skin"`

### Line 1120
```text
        print("Category:", DEMO_MAP.get(lab, lab))
```
**What it does:** Show a message on the screen for the student. `print("Category:", DEMO_MAP.get(lab, lab))`

### Line 1121
```text
        print("Please see a doctor for real care.")
```
**What it does:** Show a message on the screen for the student. `print("Please see a doctor for real care.")`

### Line 1122
```text
        print("Kid meaning: models map text to rough categories, never replace doctors.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: models map text to rough categories, never replace doctors.")`

### Line 1123
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1124
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1125
```text
    if k == "budget":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "budget":`

### Line 1126
```text
        spends = []
```
**What it does:** Store a value in a variable for later use. `spends = []`

### Line 1127
```text
        for i in range(5):
```
**What it does:** Loop: repeat the indented block for each item. `for i in range(5):`

### Line 1128
```text
            cat = ask(f"Spend {i+1} category: ").lower() or "other"
```
**What it does:** Store a value in a variable for later use. `cat = ask(f"Spend {i+1} category: ").lower() or "other"`

### Line 1129
```text
            amt = float(ask("Amount: ") or "0")
```
**What it does:** Store a value in a variable for later use. `amt = float(ask("Amount: ") or "0")`

### Line 1130
```text
            spends.append((cat, amt))
```
**What it does:** Step inside `special()`: `spends.append((cat, amt))`

### Line 1131
```text
        total = sum(a for _, a in spends)
```
**What it does:** Store a value in a variable for later use. `total = sum(a for _, a in spends)`

### Line 1132
```text
        by = {}
```
**What it does:** Store a value in a variable for later use. `by = {}`

### Line 1133
```text
        for c, a in spends:
```
**What it does:** Loop: repeat the indented block for each item. `for c, a in spends:`

### Line 1134
```text
            by[c] = by.get(c, 0) + a
```
**What it does:** Step inside `special()`: `by[c] = by.get(c, 0) + a`

### Line 1135
```text
        print("Total:", total)
```
**What it does:** Show a message on the screen for the student. `print("Total:", total)`

### Line 1136
```text
        for c, a in sorted(by.items(), key=lambda x: -x[1]):
```
**What it does:** Loop: repeat the indented block for each item. `for c, a in sorted(by.items(), key=lambda x: -x[1]):`

### Line 1137
```text
            print(f"- {c}: {a}")
```
**What it does:** Show a message on the screen for the student. `print(f"- {c}: {a}")`

### Line 1138
```text
        top = max(by, key=by.get) if by else "other"
```
**What it does:** Store a value in a variable for later use. `top = max(by, key=by.get) if by else "other"`

### Line 1139
```text
        print("Tip: reduce", top, "and save", round(total * 0.1, 2))
```
**What it does:** Show a message on the screen for the student. `print("Tip: reduce", top, "and save", round(total * 0.1, 2))`

### Line 1140
```text
        print("Kid meaning: spending patterns create smart tips.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: spending patterns create smart tips.")`

### Line 1141
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1142
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1143
```text
    if k == "capstone_setup":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "capstone_setup":`

### Line 1144
```text
        problem = ask("School/village problem: ")
```
**What it does:** Store a value in a variable for later use. `problem = ask("School/village problem: ")`

### Line 1145
```text
        users = ask("Who is helped: ")
```
**What it does:** Store a value in a variable for later use. `users = ask("Who is helped: ")`

### Line 1146
```text
        data = ask("What data/signals: ")
```
**What it does:** Store a value in a variable for later use. `data = ask("What data/signals: ")`

### Line 1147
```text
        model = ask("AI idea vision/nlp/rules: ")
```
**What it does:** Store a value in a variable for later use. `model = ask("AI idea vision/nlp/rules: ")`

### Line 1148
```text
        plan = (
```
**What it does:** Store a value in a variable for later use. `plan = (`

### Line 1149
```text
            "MEGA AI APP PLAN\n"
```
**What it does:** Step inside `special()`: `"MEGA AI APP PLAN\n"`

### Line 1150
```text
            f"Problem: {problem}\n"
```
**What it does:** Step inside `special()`: `f"Problem: {problem}\n"`

### Line 1151
```text
            f"Users: {users}\n"
```
**What it does:** Step inside `special()`: `f"Users: {users}\n"`

### Line 1152
```text
            f"Data: {data}\n"
```
**What it does:** Step inside `special()`: `f"Data: {data}\n"`

### Line 1153
```text
            f"AI idea: {model}\n"
```
**What it does:** Step inside `special()`: `f"AI idea: {model}\n"`

### Line 1154
```text
            "MVP: input -> AI prediction -> result -> history\n"
```
**What it does:** Step inside `special()`: `"MVP: input -> AI prediction -> result -> history\n"`

### Line 1155
```text
            "Next: prototype and test with 3 friends.\n"
```
**What it does:** Step inside `special()`: `"Next: prototype and test with 3 friends.\n"`

### Line 1156
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1157
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 1158
```text
        path = OUT / "mega_plan.txt"
```
**What it does:** Store a value in a variable for later use. `path = OUT / "mega_plan.txt"`

### Line 1159
```text
        path.write_text(plan, encoding="utf-8")
```
**What it does:** Step inside `special()`: `path.write_text(plan, encoding="utf-8")`

### Line 1160
```text
        print(plan)
```
**What it does:** Show a message on the screen for the student. `print(plan)`

### Line 1161
```text
        print("Saved", path)
```
**What it does:** Show a message on the screen for the student. `print("Saved", path)`

### Line 1162
```text
        print("Kid meaning: great AI apps start with a clear plan.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: great AI apps start with a clear plan.")`

### Line 1163
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1164
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1165
```text
    if k == "capstone_polish":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "capstone_polish":`

### Line 1166
```text
        items = [
```
**What it does:** Store a value in a variable for later use. `items = [`

### Line 1167
```text
            "App runs without crash",
```
**What it does:** Step inside `special()`: `"App runs without crash",`

### Line 1168
```text
            "README explains usage",
```
**What it does:** Step inside `special()`: `"README explains usage",`

### Line 1169
```text
            "Sample data included",
```
**What it does:** Step inside `special()`: `"Sample data included",`

### Line 1170
```text
            "Privacy warning added",
```
**What it does:** Step inside `special()`: `"Privacy warning added",`

### Line 1171
```text
            "Demo script practiced",
```
**What it does:** Step inside `special()`: `"Demo script practiced",`

### Line 1172
```text
        ]
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1173
```text
        st = {}
```
**What it does:** Store a value in a variable for later use. `st = {}`

### Line 1174
```text
        for i, it in enumerate(items, 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i, it in enumerate(items, 1):`

### Line 1175
```text
            st[it] = ask(f"{i}) {it} done? yes/no: ").lower() in {"yes", "y"}
```
**What it does:** Step inside `special()`: `st[it] = ask(f"{i}) {it} done? yes/no: ").lower() in {"yes", "y"}`

### Line 1176
```text
        ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 1177
```text
        path = OUT / "polish_checklist.json"
```
**What it does:** Store a value in a variable for later use. `path = OUT / "polish_checklist.json"`

### Line 1178
```text
        path.write_text(json.dumps(st, indent=2), encoding="utf-8")
```
**What it does:** Step inside `special()`: `path.write_text(json.dumps(st, indent=2), encoding="utf-8")`

### Line 1179
```text
        print("Ready score:", sum(1 for v in st.values() if v), "/", len(items))
```
**What it does:** Show a message on the screen for the student. `print("Ready score:", sum(1 for v in st.values() if v), "/", len(items))`

### Line 1180
```text
        print("Saved", path)
```
**What it does:** Show a message on the screen for the student. `print("Saved", path)`

### Line 1181
```text
        print("Kid meaning: polish makes projects presentation-ready.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: polish makes projects presentation-ready.")`

### Line 1182
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1183
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1184
```text
    if k == "auth_voice":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "auth_voice":`

### Line 1185
```text
        print("Demo owner passphrase: open sesame")
```
**What it does:** Show a message on the screen for the student. `print("Demo owner passphrase: open sesame")`

### Line 1186
```text
        print("1) Type passphrase + style")
```
**What it does:** Show a message on the screen for the student. `print("1) Type passphrase + style")`

### Line 1187
```text
        print("2) Live mic: record voice fingerprint + type passphrase")
```
**What it does:** Show a message on the screen for the student. `print("2) Live mic: record voice fingerprint + type passphrase")`

### Line 1188
```text
        print("3) Speak passphrase (speech-to-text) + mic fingerprint")
```
**What it does:** Show a message on the screen for the student. `print("3) Speak passphrase (speech-to-text) + mic fingerprint")`

### Line 1189
```text
        mode = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1190
```text
        if mode == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if mode == "2":`

### Line 1191
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1192
```text
                wav = record_microphone(2.5)
```
**What it does:** Store a value in a variable for later use. `wav = record_microphone(2.5)`

### Line 1193
```text
                feats = load_audio_features(wav)
```
**What it does:** Store a value in a variable for later use. `feats = load_audio_features(wav)`

### Line 1194
```text
                # Owner style heuristic: mid energy + mid zcr ≈ style 2
```
**What it does:** Comment for humans: Owner style heuristic: mid energy + mid zcr ≈ style 2

### Line 1195
```text
                style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)
```
**What it does:** Store a value in a variable for later use. `style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)`

### Line 1196
```text
                style_score = max(1, min(3, style_score))
```
**What it does:** Store a value in a variable for later use. `style_score = max(1, min(3, style_score))`

### Line 1197
```text
                print("Voice style estimate from mic:", style_score)
```
**What it does:** Show a message on the screen for the student. `print("Voice style estimate from mic:", style_score)`

### Line 1198
```text
                said = ask("Passphrase (type): ").lower()
```
**What it does:** Store a value in a variable for later use. `said = ask("Passphrase (type): ").lower()`

### Line 1199
```text
                style = str(style_score)
```
**What it does:** Store a value in a variable for later use. `style = str(style_score)`

### Line 1200
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1201
```text
                print("Mic failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Mic failed:", exc)`

### Line 1202
```text
                said = ask("Passphrase: ").lower()
```
**What it does:** Store a value in a variable for later use. `said = ask("Passphrase: ").lower()`

### Line 1203
```text
                style = ask("Voice style number 1-3 (owner=2): ")
```
**What it does:** Store a value in a variable for later use. `style = ask("Voice style number 1-3 (owner=2): ")`

### Line 1204
```text
        elif mode == "3":
```
**What it does:** Else-if branch: another condition to check. Code: `elif mode == "3":`

### Line 1205
```text
            said = speech_to_text(3.0).lower()
```
**What it does:** Store a value in a variable for later use. `said = speech_to_text(3.0).lower()`

### Line 1206
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1207
```text
                wav = record_microphone(2.0)
```
**What it does:** Store a value in a variable for later use. `wav = record_microphone(2.0)`

### Line 1208
```text
                feats = load_audio_features(wav)
```
**What it does:** Store a value in a variable for later use. `feats = load_audio_features(wav)`

### Line 1209
```text
                style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)
```
**What it does:** Store a value in a variable for later use. `style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)`

### Line 1210
```text
                style = str(max(1, min(3, style_score)))
```
**What it does:** Store a value in a variable for later use. `style = str(max(1, min(3, style_score)))`

### Line 1211
```text
                print("Voice style estimate:", style)
```
**What it does:** Show a message on the screen for the student. `print("Voice style estimate:", style)`

### Line 1212
```text
            except Exception:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1213
```text
                style = ask("Voice style number 1-3 (owner=2): ")
```
**What it does:** Store a value in a variable for later use. `style = ask("Voice style number 1-3 (owner=2): ")`

### Line 1214
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1215
```text
            said = ask("Passphrase: ").lower()
```
**What it does:** Store a value in a variable for later use. `said = ask("Passphrase: ").lower()`

### Line 1216
```text
            style = ask("Voice style number 1-3 (owner=2): ")
```
**What it does:** Store a value in a variable for later use. `style = ask("Voice style number 1-3 (owner=2): ")`

### Line 1217
```text
        print("UNLOCKED" if said == "open sesame" and style == "2" else "LOCKED")
```
**What it does:** Show a message on the screen for the student. `print("UNLOCKED" if said == "open sesame" and style == "2" else "LOCKED")`

### Line 1218
```text
        print("Kid meaning: secret words + voice fingerprint style unlock access.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: secret words + voice fingerprint style unlock access.")`

### Line 1219
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1220
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1221
```text
    if k == "vision_overlay":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "vision_overlay":`

### Line 1222
```text
        print("1) Demo sample  2) Camera live  3) File path")
```
**What it does:** Show a message on the screen for the student. `print("1) Demo sample  2) Camera live  3) File path")`

### Line 1223
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1224
```text
        path = None
```
**What it does:** Store a value in a variable for later use. `path = None`

### Line 1225
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1226
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1227
```text
                path = capture_from_camera("Face the camera — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera("Face the camera — SPACE=snap")`

### Line 1228
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1229
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1230
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1231
```text
            feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1232
```text
        elif c == "3":
```
**What it does:** Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 1233
```text
            path = Path(ask("Path: ")).expanduser()
```
**What it does:** Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1234
```text
            if not path.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1235
```text
                print("File not found")
```
**What it does:** Show a message on the screen for the student. `print("File not found")`

### Line 1236
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1237
```text
            feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1238
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1239
```text
            item = pick_sample(training)
```
**What it does:** Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1240
```text
            if not item:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1241
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1242
```text
            _, feats, path = item
```
**What it does:** Step inside `special()`: `_, feats, path = item`

### Line 1243
```text
        print("Using", path.name if path else "?")
```
**What it does:** Show a message on the screen for the student. `print("Using", path.name if path else "?")`

### Line 1244
```text
        print("Eye-line estimate y=", round(0.35 + feats.get("mean", 0) * 0.05, 3))
```
**What it does:** Show a message on the screen for the student. `print("Eye-line estimate y=", round(0.35 + feats.get("mean", 0) * 0.05, 3))`

### Line 1245
```text
        if Image is not None and path is not None and path.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if Image is not None and path is not None and path.exists():`

### Line 1246
```text
            img = Image.open(path).convert("RGB").resize((128, 128))
```
**What it does:** Store a value in a variable for later use. `img = Image.open(path).convert("RGB").resize((128, 128))`

### Line 1247
```text
            d = ImageDraw.Draw(img)
```
**What it does:** Store a value in a variable for later use. `d = ImageDraw.Draw(img)`

### Line 1248
```text
            d.rectangle((30, 40, 55, 55), outline=(20, 20, 200), width=2)
```
**What it does:** Step inside `special()`: `d.rectangle((30, 40, 55, 55), outline=(20, 20, 200), width=2)`

### Line 1249
```text
            d.rectangle((73, 40, 98, 55), outline=(20, 20, 200), width=2)
```
**What it does:** Step inside `special()`: `d.rectangle((73, 40, 98, 55), outline=(20, 20, 200), width=2)`

### Line 1250
```text
            d.line((55, 48, 73, 48), fill=(20, 20, 200), width=2)
```
**What it does:** Step inside `special()`: `d.line((55, 48, 73, 48), fill=(20, 20, 200), width=2)`

### Line 1251
```text
            ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 1252
```text
            outp = OUT / "glasses_preview.png"
```
**What it does:** Store a value in a variable for later use. `outp = OUT / "glasses_preview.png"`

### Line 1253
```text
            img.save(outp)
```
**What it does:** Step inside `special()`: `img.save(outp)`

### Line 1254
```text
            print("Preview:", outp)
```
**What it does:** Show a message on the screen for the student. `print("Preview:", outp)`

### Line 1255
```text
        print("Kid meaning: face points help place AR glasses.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: face points help place AR glasses.")`

### Line 1256
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1257
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1258
```text
    if k == "vision_count":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "vision_count":`

### Line 1259
```text
        print("1) Count demo samples  2) Live camera snap (counts as +1 item)")
```
**What it does:** Show a message on the screen for the student. `print("1) Count demo samples  2) Live camera snap (counts as +1 item)")`

### Line 1260
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1261
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1262
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1263
```text
                path = capture_from_camera("Hold item in green box — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera("Hold item in green box — SPACE=snap")`

### Line 1264
```text
                print("Detected item frame:", path.name)
```
**What it does:** Show a message on the screen for the student. `print("Detected item frame:", path.name)`

### Line 1265
```text
                print("Total live detections this run: 1")
```
**What it does:** Show a message on the screen for the student. `print("Total live detections this run: 1")`

### Line 1266
```text
                print("(In factories, each frame crossing a line adds one.)")
```
**What it does:** Show a message on the screen for the student. `print("(In factories, each frame crossing a line adds one.)")`

### Line 1267
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1268
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1269
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1270
```text
        for i, (_, _, path) in enumerate(training, 1):
```
**What it does:** Loop: repeat the indented block for each item. `for i, (_, _, path) in enumerate(training, 1):`

### Line 1271
```text
            print("Item", i, path.name)
```
**What it does:** Show a message on the screen for the student. `print("Item", i, path.name)`

### Line 1272
```text
        print("Total:", len(training))
```
**What it does:** Show a message on the screen for the student. `print("Total:", len(training))`

### Line 1273
```text
        print("Kid meaning: each detection adds one to the counter.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: each detection adds one to the counter.")`

### Line 1274
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1275
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1276
```text
    if k == "vision_motion":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "vision_motion":`

### Line 1277
```text
        print("1) Compare two demo samples  2) Live: two camera snaps")
```
**What it does:** Show a message on the screen for the student. `print("1) Compare two demo samples  2) Live: two camera snaps")`

### Line 1278
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1279
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1280
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1281
```text
                print("Snap 1 — empty / still scene")
```
**What it does:** Show a message on the screen for the student. `print("Snap 1 — empty / still scene")`

### Line 1282
```text
                p1 = capture_from_camera("STILL scene — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `p1 = capture_from_camera("STILL scene — SPACE=snap")`

### Line 1283
```text
                print("Snap 2 — move or add object")
```
**What it does:** Show a message on the screen for the student. `print("Snap 2 — move or add object")`

### Line 1284
```text
                p2 = capture_from_camera("MOTION scene — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `p2 = capture_from_camera("MOTION scene — SPACE=snap")`

### Line 1285
```text
                d = feat_dist(load_image_features(p1), load_image_features(p2))
```
**What it does:** Store a value in a variable for later use. `d = feat_dist(load_image_features(p1), load_image_features(p2))`

### Line 1286
```text
                lab = "motion" if d > 0.05 else "still"
```
**What it does:** Store a value in a variable for later use. `lab = "motion" if d > 0.05 else "still"`

### Line 1287
```text
                print("Difference:", round(d, 4))
```
**What it does:** Show a message on the screen for the student. `print("Difference:", round(d, 4))`

### Line 1288
```text
                print("Result:", DEMO_MAP.get(lab, lab))
```
**What it does:** Show a message on the screen for the student. `print("Result:", DEMO_MAP.get(lab, lab))`

### Line 1289
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1290
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1291
```text
            print("Kid meaning: large frame differences mean motion.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: large frame differences mean motion.")`

### Line 1292
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1293
```text
        if len(training) < 2:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if len(training) < 2:`

### Line 1294
```text
            print("Need at least 2 samples")
```
**What it does:** Show a message on the screen for the student. `print("Need at least 2 samples")`

### Line 1295
```text
            return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1296
```text
        d = feat_dist(training[0][1], training[1][1])
```
**What it does:** Store a value in a variable for later use. `d = feat_dist(training[0][1], training[1][1])`

### Line 1297
```text
        lab = "motion" if d > 0.05 else "still"
```
**What it does:** Store a value in a variable for later use. `lab = "motion" if d > 0.05 else "still"`

### Line 1298
```text
        print("Difference:", round(d, 4))
```
**What it does:** Show a message on the screen for the student. `print("Difference:", round(d, 4))`

### Line 1299
```text
        print("Result:", DEMO_MAP.get(lab, lab))
```
**What it does:** Show a message on the screen for the student. `print("Result:", DEMO_MAP.get(lab, lab))`

### Line 1300
```text
        print("Kid meaning: large frame differences mean motion.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: large frame differences mean motion.")`

### Line 1301
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1302
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1303
```text
    if k == "vision_measure":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "vision_measure":`

### Line 1304
```text
        print("1) Demo sample  2) Camera live  3) File path")
```
**What it does:** Show a message on the screen for the student. `print("1) Demo sample  2) Camera live  3) File path")`

### Line 1305
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1306
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1307
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1308
```text
                path = capture_from_camera("Stand in frame — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera("Stand in frame — SPACE=snap")`

### Line 1309
```text
                feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1310
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1311
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1312
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1313
```text
        elif c == "3":
```
**What it does:** Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 1314
```text
            path = Path(ask("Path: ")).expanduser()
```
**What it does:** Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1315
```text
            if not path.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1316
```text
                print("Missing file")
```
**What it does:** Show a message on the screen for the student. `print("Missing file")`

### Line 1317
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1318
```text
            feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1319
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1320
```text
            item = pick_sample(training)
```
**What it does:** Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1321
```text
            if not item:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1322
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1323
```text
            _, feats, path = item
```
**What it does:** Step inside `special()`: `_, feats, path = item`

### Line 1324
```text
        height = round(120 + feats.get("edge", 0) * 80, 1)
```
**What it does:** Store a value in a variable for later use. `height = round(120 + feats.get("edge", 0) * 80, 1)`

### Line 1325
```text
        arm = round(height * 0.98, 1)
```
**What it does:** Store a value in a variable for later use. `arm = round(height * 0.98, 1)`

### Line 1326
```text
        print("Image:", path.name if path else "?")
```
**What it does:** Show a message on the screen for the student. `print("Image:", path.name if path else "?")`

### Line 1327
```text
        print("Relative height units:", height)
```
**What it does:** Show a message on the screen for the student. `print("Relative height units:", height)`

### Line 1328
```text
        print("Relative arm span units:", arm)
```
**What it does:** Show a message on the screen for the student. `print("Relative arm span units:", arm)`

### Line 1329
```text
        print("Kid meaning: body boxes become measurements with calibration.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: body boxes become measurements with calibration.")`

### Line 1330
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1331
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1332
```text
    if k == "music_gesture":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "music_gesture":`

### Line 1333
```text
        print("1) Type hand zone 1-5  2) Camera: map brightness band to zone")
```
**What it does:** Show a message on the screen for the student. `print("1) Type hand zone 1-5  2) Camera: map brightness band to zone")`

### Line 1334
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1335
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1336
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1337
```text
                path = capture_from_camera("Move hand left/right — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera("Move hand left/right — SPACE=snap")`

### Line 1338
```text
                feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1339
```text
                # Map mean brightness / edge into zone 1-5
```
**What it does:** Comment for humans: Map mean brightness / edge into zone 1-5

### Line 1340
```text
                zone_n = 1 + int(min(4, max(0, feats.get("mean", 0.5) * 5)))
```
**What it does:** Store a value in a variable for later use. `zone_n = 1 + int(min(4, max(0, feats.get("mean", 0.5) * 5)))`

### Line 1341
```text
                zone = str(zone_n)
```
**What it does:** Store a value in a variable for later use. `zone = str(zone_n)`

### Line 1342
```text
                print("Estimated zone from image:", zone)
```
**What it does:** Show a message on the screen for the student. `print("Estimated zone from image:", zone)`

### Line 1343
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1344
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1345
```text
                zone = ask("Hand zone 1-5: ")
```
**What it does:** Store a value in a variable for later use. `zone = ask("Hand zone 1-5: ")`

### Line 1346
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1347
```text
            zone = ask("Hand zone 1-5: ")
```
**What it does:** Store a value in a variable for later use. `zone = ask("Hand zone 1-5: ")`

### Line 1348
```text
        notes = {"1": "C", "2": "D", "3": "E", "4": "F", "5": "G"}
```
**What it does:** Store a value in a variable for later use. `notes = {"1": "C", "2": "D", "3": "E", "4": "F", "5": "G"}`

### Line 1349
```text
        print("Playing:", notes.get(zone, "C"))
```
**What it does:** Show a message on the screen for the student. `print("Playing:", notes.get(zone, "C"))`

### Line 1350
```text
        print("Kid meaning: gesture zones map to notes.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: gesture zones map to notes.")`

### Line 1351
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1352
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1353
```text
    if k in ("vision_match", "vision_match_db"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k in ("vision_match", "vision_match_db"):`

### Line 1354
```text
        print("1) Demo sample  2) Camera live  3) File path")
```
**What it does:** Show a message on the screen for the student. `print("1) Demo sample  2) Camera live  3) File path")`

### Line 1355
```text
        c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1356
```text
        if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1357
```text
            try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1358
```text
                path = capture_from_camera("Face camera — SPACE=snap")
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera("Face camera — SPACE=snap")`

### Line 1359
```text
                feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1360
```text
            except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1361
```text
                print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1362
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1363
```text
        elif c == "3":
```
**What it does:** Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 1364
```text
            path = Path(ask("Path: ")).expanduser()
```
**What it does:** Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1365
```text
            if not path.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1366
```text
                print("Missing file")
```
**What it does:** Show a message on the screen for the student. `print("Missing file")`

### Line 1367
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1368
```text
            feats = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1369
```text
        else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1370
```text
            item = pick_sample(training)
```
**What it does:** Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1371
```text
            if not item:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1372
```text
                return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1373
```text
            _, feats, path = item
```
**What it does:** Step inside `special()`: `_, feats, path = item`

### Line 1374
```text
        lab, conf, nearest = classify(feats, training)
```
**What it does:** Step inside `special()`: `lab, conf, nearest = classify(feats, training)`

### Line 1375
```text
        print("Image:", path.name if path else "?")
```
**What it does:** Show a message on the screen for the student. `print("Image:", path.name if path else "?")`

### Line 1376
```text
        print("Match:", lab, f"({conf:.0%})")
```
**What it does:** Show a message on the screen for the student. `print("Match:", lab, f"({conf:.0%})")`

### Line 1377
```text
        print("Nearest:", nearest)
```
**What it does:** Show a message on the screen for the student. `print("Nearest:", nearest)`

### Line 1378
```text
        if k == "vision_match_db":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if k == "vision_match_db":`

### Line 1379
```text
            ensure_out()
```
**What it does:** Step inside `special()`: `ensure_out()`

### Line 1380
```text
            att = OUT / "attendance.csv"
```
**What it does:** Store a value in a variable for later use. `att = OUT / "attendance.csv"`

### Line 1381
```text
            new = not att.exists()
```
**What it does:** Store a value in a variable for later use. `new = not att.exists()`

### Line 1382
```text
            with att.open("a", newline="", encoding="utf-8") as f:
```
**What it does:** Open a resource (file/mic) safely and close it automatically. `with att.open("a", newline="", encoding="utf-8") as f:`

### Line 1383
```text
                w = csv.writer(f)
```
**What it does:** Store a value in a variable for later use. `w = csv.writer(f)`

### Line 1384
```text
                if new:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if new:`

### Line 1385
```text
                    w.writerow(["name", "status"])
```
**What it does:** Step inside `special()`: `w.writerow(["name", "status"])`

### Line 1386
```text
                w.writerow([lab, "present"])
```
**What it does:** Step inside `special()`: `w.writerow([lab, "present"])`

### Line 1387
```text
            print("Attendance:", att)
```
**What it does:** Show a message on the screen for the student. `print("Attendance:", att)`

### Line 1388
```text
        print("Kid meaning: feature vectors match identities in a tiny database.")
```
**What it does:** Show a message on the screen for the student. `print("Kid meaning: feature vectors match identities in a tiny database.")`

### Line 1389
```text
        return True
```
**What it does:** Exit this function and send a value back to the caller. `return True`

### Line 1390
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1391
```text
    return False
```
**What it does:** Exit this function and send a value back to the caller. `return False`

### Line 1392
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1393
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1394
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 1395
```text
# Main menu — demo + file + live camera + live mic
```
**What it does:** Comment for humans: Main menu — demo + file + live camera + live mic

### Line 1396
```text
# ---------------------------------------------------------------------------
```
**What it does:** Comment for humans: ---------------------------------------------------------------------------

### Line 1397
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1398
```text
def main():
```
**What it does:** Program entry: show tools, load samples, run menu or special kind.

### Line 1399
```text
    print(TITLE)
```
**What it does:** Show a message on the screen for the student. `print(TITLE)`

### Line 1400
```text
    print("Concept:", CONCEPT)
```
**What it does:** Show a message on the screen for the student. `print("Concept:", CONCEPT)`

### Line 1401
```text
    print_live_status()
```
**What it does:** Step inside `main()`: `print_live_status()`

### Line 1402
```text
    training = collect_training()
```
**What it does:** Store a value in a variable for later use. `training = collect_training()`

### Line 1403
```text
    print("Training items:", len(training))
```
**What it does:** Show a message on the screen for the student. `print("Training items:", len(training))`

### Line 1404
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1405
```text
    # Kind-specific apps (may include their own live sub-menus)
```
**What it does:** Comment for humans: Kind-specific apps (may include their own live sub-menus)

### Line 1406
```text
    if special(training):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if special(training):`

### Line 1407
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1408
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1409
```text
    # Generic classifier apps
```
**What it does:** Comment for humans: Generic classifier apps

### Line 1410
```text
    print("")
```
**What it does:** Show a message on the screen for the student. `print("")`

### Line 1411
```text
    print("1) Demo sample")
```
**What it does:** Show a message on the screen for the student. `print("1) Demo sample")`

### Line 1412
```text
    print("2) File path or typed text")
```
**What it does:** Show a message on the screen for the student. `print("2) File path or typed text")`

### Line 1413
```text
    if KIND in VISION_KINDS or KIND.startswith("vision") or KIND.startswith("tf_"):
```
**What it does:** Decision: run the next indented block only when this condition is true. `if KIND in VISION_KINDS or KIND.startswith("vision") or KIND.startswith("tf_"):`

### Line 1414
```text
        print("3) Camera live (webcam snap)")
```
**What it does:** Show a message on the screen for the student. `print("3) Camera live (webcam snap)")`

### Line 1415
```text
    else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1416
```text
        print("3) Camera live (optional — for image projects)")
```
**What it does:** Show a message on the screen for the student. `print("3) Camera live (optional — for image projects)")`

### Line 1417
```text
    if KIND in AUDIO_KINDS or KIND in SPEECH_TEXT_KINDS or KIND == "text_class":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if KIND in AUDIO_KINDS or KIND in SPEECH_TEXT_KINDS or KIND == "text_class":`

### Line 1418
```text
        print("4) Mic live (record / speech)")
```
**What it does:** Show a message on the screen for the student. `print("4) Mic live (record / speech)")`

### Line 1419
```text
    else:
```
**What it does:** Else branch: runs when the matching if condition was false.

### Line 1420
```text
        print("4) Mic live (optional — for audio/voice projects)")
```
**What it does:** Show a message on the screen for the student. `print("4) Mic live (optional — for audio/voice projects)")`

### Line 1421
```text
    print("5) Quit")
```
**What it does:** Show a message on the screen for the student. `print("5) Quit")`

### Line 1422
```text
    c = ask("Choose: ")
```
**What it does:** Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1423
```text
    if c == "5":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "5":`

### Line 1424
```text
        print("Bye!")
```
**What it does:** Show a message on the screen for the student. `print("Bye!")`

### Line 1425
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1426
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1427
```text
    source = "demo"
```
**What it does:** Store a value in a variable for later use. `source = "demo"`

### Line 1428
```text
    features = None
```
**What it does:** Store a value in a variable for later use. `features = None`

### Line 1429
```text
    path = None
```
**What it does:** Store a value in a variable for later use. `path = None`

### Line 1430
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1431
```text
    text_kinds = {
```
**What it does:** Store a value in a variable for later use. `text_kinds = {`

### Line 1432
```text
        "text_class",
```
**What it does:** Step inside `main()`: `"text_class",`

### Line 1433
```text
        "dashboard",
```
**What it does:** Step inside `main()`: `"dashboard",`

### Line 1434
```text
        "assistant",
```
**What it does:** Step inside `main()`: `"assistant",`

### Line 1435
```text
        "writing",
```
**What it does:** Step inside `main()`: `"writing",`

### Line 1436
```text
        "chatbot",
```
**What it does:** Step inside `main()`: `"chatbot",`

### Line 1437
```text
        "translate",
```
**What it does:** Step inside `main()`: `"translate",`

### Line 1438
```text
        "qa",
```
**What it does:** Step inside `main()`: `"qa",`

### Line 1439
```text
        "tutor",
```
**What it does:** Step inside `main()`: `"tutor",`

### Line 1440
```text
        "prompt_arena",
```
**What it does:** Step inside `main()`: `"prompt_arena",`

### Line 1441
```text
    }
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1442
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1443
```text
    if c == "3":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "3":`

### Line 1444
```text
        # Live camera path
```
**What it does:** Comment for humans: Live camera path

### Line 1445
```text
        try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1446
```text
            path = capture_from_camera()
```
**What it does:** Store a value in a variable for later use. `path = capture_from_camera()`

### Line 1447
```text
            source = str(path)
```
**What it does:** Store a value in a variable for later use. `source = str(path)`

### Line 1448
```text
            features = load_image_features(path)
```
**What it does:** Store a value in a variable for later use. `features = load_image_features(path)`

### Line 1449
```text
            classify_path_or_features(path, features, training, source)
```
**What it does:** Step inside `main()`: `classify_path_or_features(path, features, training, source)`

### Line 1450
```text
        except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1451
```text
            print("Camera failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1452
```text
            again = ask("Try demo mode instead? yes/no: ").lower()
```
**What it does:** Store a value in a variable for later use. `again = ask("Try demo mode instead? yes/no: ").lower()`

### Line 1453
```text
            if again in {"yes", "y"}:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if again in {"yes", "y"}:`

### Line 1454
```text
                item = pick_sample(training)
```
**What it does:** Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1455
```text
                if not item:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1456
```text
                    return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1457
```text
                _, features, path = item
```
**What it does:** Step inside `main()`: `_, features, path = item`

### Line 1458
```text
                classify_path_or_features(path, features, training, str(path))
```
**What it does:** Step inside `main()`: `classify_path_or_features(path, features, training, str(path))`

### Line 1459
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1460
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1461
```text
    if c == "4":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "4":`

### Line 1462
```text
        # Live mic / speech path
```
**What it does:** Comment for humans: Live mic / speech path

### Line 1463
```text
        if KIND in SPEECH_TEXT_KINDS or KIND == "text_class":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if KIND in SPEECH_TEXT_KINDS or KIND == "text_class":`

### Line 1464
```text
            text = speech_to_text(4.0)
```
**What it does:** Store a value in a variable for later use. `text = speech_to_text(4.0)`

### Line 1465
```text
            features = text_features(text)
```
**What it does:** Store a value in a variable for later use. `features = text_features(text)`

### Line 1466
```text
            source = "live_speech:" + text[:40]
```
**What it does:** Store a value in a variable for later use. `source = "live_speech:" + text[:40]`

### Line 1467
```text
            for L in LABELS:
```
**What it does:** Loop: repeat the indented block for each item. `for L in LABELS:`

### Line 1468
```text
                if L.replace("_", " ") in text.lower() or L in text.lower():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if L.replace("_", " ") in text.lower() or L in text.lower():`

### Line 1469
```text
                    print_result(source, L, 0.9, "keyword", features)
```
**What it does:** Step inside `main()`: `print_result(source, L, 0.9, "keyword", features)`

### Line 1470
```text
                    return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1471
```text
            lab, conf, nearest = classify(
```
**What it does:** Step inside `main()`: `lab, conf, nearest = classify(`

### Line 1472
```text
                features,
```
**What it does:** Step inside `main()`: `features,`

### Line 1473
```text
                training or [(L, text_features(L), Path(L)) for L in LABELS],
```
**What it does:** Step inside `main()`: `training or [(L, text_features(L), Path(L)) for L in LABELS],`

### Line 1474
```text
            )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1475
```text
            print_result(source, lab, conf, nearest, features)
```
**What it does:** Step inside `main()`: `print_result(source, lab, conf, nearest, features)`

### Line 1476
```text
            return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1477
```text
        # Pure audio fingerprint projects
```
**What it does:** Comment for humans: Pure audio fingerprint projects

### Line 1478
```text
        try:
```
**What it does:** Start a try block: attempt optional code that might fail (missing package).

### Line 1479
```text
            path = record_microphone(3.0)
```
**What it does:** Store a value in a variable for later use. `path = record_microphone(3.0)`

### Line 1480
```text
            source = str(path)
```
**What it does:** Store a value in a variable for later use. `source = str(path)`

### Line 1481
```text
            features = load_audio_features(path)
```
**What it does:** Store a value in a variable for later use. `features = load_audio_features(path)`

### Line 1482
```text
            classify_path_or_features(path, features, training, source)
```
**What it does:** Step inside `main()`: `classify_path_or_features(path, features, training, source)`

### Line 1483
```text
        except Exception as exc:
```
**What it does:** If the try block fails, run this recovery path instead of crashing.

### Line 1484
```text
            print("Mic failed:", exc)
```
**What it does:** Show a message on the screen for the student. `print("Mic failed:", exc)`

### Line 1485
```text
            again = ask("Use a demo sample instead? yes/no: ").lower()
```
**What it does:** Store a value in a variable for later use. `again = ask("Use a demo sample instead? yes/no: ").lower()`

### Line 1486
```text
            if again in {"yes", "y"}:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if again in {"yes", "y"}:`

### Line 1487
```text
                item = pick_sample(training)
```
**What it does:** Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1488
```text
                if item:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if item:`

### Line 1489
```text
                    _, features, path = item
```
**What it does:** Step inside `main()`: `_, features, path = item`

### Line 1490
```text
                    classify_path_or_features(path, features, training, str(path))
```
**What it does:** Step inside `main()`: `classify_path_or_features(path, features, training, str(path))`

### Line 1491
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1492
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1493
```text
    if c == "2" and KIND in text_kinds:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2" and KIND in text_kinds:`

### Line 1494
```text
        text = ask("Type text: ")
```
**What it does:** Store a value in a variable for later use. `text = ask("Type text: ")`

### Line 1495
```text
        features = text_features(text)
```
**What it does:** Store a value in a variable for later use. `features = text_features(text)`

### Line 1496
```text
        source = "typed_text"
```
**What it does:** Store a value in a variable for later use. `source = "typed_text"`

### Line 1497
```text
        for L in LABELS:
```
**What it does:** Loop: repeat the indented block for each item. `for L in LABELS:`

### Line 1498
```text
            if L.replace("_", " ") in text.lower() or L in text.lower():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if L.replace("_", " ") in text.lower() or L in text.lower():`

### Line 1499
```text
                print_result(source, L, 0.9, "keyword", features)
```
**What it does:** Step inside `main()`: `print_result(source, L, 0.9, "keyword", features)`

### Line 1500
```text
                return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1501
```text
        lab, conf, nearest = classify(
```
**What it does:** Step inside `main()`: `lab, conf, nearest = classify(`

### Line 1502
```text
            features,
```
**What it does:** Step inside `main()`: `features,`

### Line 1503
```text
            training or [(L, text_features(L), Path(L)) for L in LABELS],
```
**What it does:** Step inside `main()`: `training or [(L, text_features(L), Path(L)) for L in LABELS],`

### Line 1504
```text
        )
```
**What it does:** Closing bracket for a multi-line expression started above.

### Line 1505
```text
        print_result(source, lab, conf, nearest, features)
```
**What it does:** Step inside `main()`: `print_result(source, lab, conf, nearest, features)`

### Line 1506
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1507
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1508
```text
    if c == "2":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1509
```text
        path = Path(ask("Path: ")).expanduser()
```
**What it does:** Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1510
```text
        if not path.exists():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1511
```text
            text = ask("File missing. Type a label/description instead: ")
```
**What it does:** Store a value in a variable for later use. `text = ask("File missing. Type a label/description instead: ")`

### Line 1512
```text
            for L in LABELS:
```
**What it does:** Loop: repeat the indented block for each item. `for L in LABELS:`

### Line 1513
```text
                if L in text.lower():
```
**What it does:** Decision: run the next indented block only when this condition is true. `if L in text.lower():`

### Line 1514
```text
                    print_result("typed", L, 0.9, "keyword", text_features(text))
```
**What it does:** Step inside `main()`: `print_result("typed", L, 0.9, "keyword", text_features(text))`

### Line 1515
```text
                    return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1516
```text
            features = text_features(text)
```
**What it does:** Store a value in a variable for later use. `features = text_features(text)`

### Line 1517
```text
            lab, conf, nearest = classify(features, training)
```
**What it does:** Step inside `main()`: `lab, conf, nearest = classify(features, training)`

### Line 1518
```text
            print_result("typed", lab, conf, nearest, features)
```
**What it does:** Step inside `main()`: `print_result("typed", lab, conf, nearest, features)`

### Line 1519
```text
            return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1520
```text
        source = str(path)
```
**What it does:** Store a value in a variable for later use. `source = str(path)`

### Line 1521
```text
        classify_path_or_features(path, None, training, source)
```
**What it does:** Step inside `main()`: `classify_path_or_features(path, None, training, source)`

### Line 1522
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1523
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1524
```text
    # Default: demo sample
```
**What it does:** Comment for humans: Default: demo sample

### Line 1525
```text
    item = pick_sample(training)
```
**What it does:** Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1526
```text
    if not item:
```
**What it does:** Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1527
```text
        return
```
**What it does:** Exit this function and send a value back to the caller. `return`

### Line 1528
```text
    _, features, path = item
```
**What it does:** Step inside `main()`: `_, features, path = item`

### Line 1529
```text
    classify_path_or_features(path, features, training, str(path))
```
**What it does:** Step inside `main()`: `classify_path_or_features(path, features, training, str(path))`

### Line 1530
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1531
```text
 
```
**What it does:** Blank line — keeps the code readable.

### Line 1532
```text
if __name__ == "__main__":
```
**What it does:** Decision: run the next indented block only when this condition is true. `if __name__ == "__main__":`

### Line 1533
```text
    main()
```
**What it does:** Step inside `main()`: `main()`



---

## Malayalam

# ലൈൻ-ബൈ-ലൈൻ ഗൈഡ്: main.py

**പ്രോജക്ട്:** Wikipedia QA Bot

താഴെ `main.py`-യിലെ ഓരോ വരിയും എന്ത് ചെയ്യുന്നു എന്ന് വിശദീകരിക്കുന്നു.

---

### Line 1
```text
#!/usr/bin/env python3
```
**What it does:** ഈ വരി: Shebang: on Mac/Linux this tells the OS to run the file with Python 3.

### Line 2
```text
"""Shared beginner AI project engine (v2 — demo + live camera/mic).
```
**What it does:** ഈ വരി: Start of a documentation string (explains the file or function).

### Line 3
```text
 
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 4
```text
Reads meta.json in the same folder to configure each project.
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 5
```text
Supports:
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 6
```text
  - Demo samples (built-in images / audio / text)
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 7
```text
  - File path or typed text
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 8
```text
  - Live camera (OpenCV) for vision projects
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 9
```text
  - Live microphone (sounddevice) for audio/voice projects
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 10
```text
  - Optional speech-to-text (SpeechRecognition) for voice-text projects
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 11
```text
 
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 12
```text
Missing hardware/packages never crash the program: you get a clear message
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 13
```text
and can fall back to demo or typed input.
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 14
```text
"""
```
**What it does:** ഈ വരി: End of the documentation string.

### Line 15
```text
from __future__ import annotations
```
**What it does:** ഈ വരി: Enable modern type-hint syntax on older Python versions.

### Line 16
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 17
```text
# --- Standard library (always available with Python) ---
```
**What it does:** ഈ വരി: Comment for humans: --- Standard library (always available with Python) ---

### Line 18
```text
import csv          # write simple result tables
```
**What it does:** ഈ വരി: Save prediction rows into simple spreadsheet-style CSV files.

### Line 19
```text
import json         # read meta.json and save portfolio state
```
**What it does:** ഈ വരി: Read project settings (meta.json) and save checklist state as JSON.

### Line 20
```text
import math         # distance math for nearest-neighbor classify
```
**What it does:** ഈ വരി: Do distance math (square root) for nearest-neighbor classification.

### Line 21
```text
import random       # AI rock-paper-scissors and tiny-net weights
```
**What it does:** ഈ വരി: Pick random AI moves and tiny-network weights for teaching demos.

### Line 22
```text
import struct       # unpack raw WAV sample bytes
```
**What it does:** ഈ വരി: Unpack raw binary WAV samples into Python integers.

### Line 23
```text
import sys          # exit codes / version checks if needed
```
**What it does:** ഈ വരി: Talk to the Python runtime (paths, versions) if needed.

### Line 24
```text
import time         # short delays for camera preview
```
**What it does:** ഈ വരി: Wait a moment for camera warm-up or auto-capture timeouts.

### Line 25
```text
import wave         # read/write WAV audio files
```
**What it does:** ഈ വരി: Read and write standard .wav microphone/sample audio files.

### Line 26
```text
from datetime import datetime  # timestamps on reports
```
**What it does:** ഈ വരി: Stamp portfolio reports with the current date and time.

### Line 27
```text
from pathlib import Path       # safe file paths on Windows/Mac/Linux
```
**What it does:** ഈ വരി: Build safe file paths that work on Windows, Mac, and Linux.

### Line 28
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 29
```text
# --- Project folder layout ---
```
**What it does:** ഈ വരി: Comment for humans: --- Project folder layout ---

### Line 30
```text
ROOT = Path(__file__).resolve().parent          # this project's folder
```
**What it does:** ഈ വരി: Absolute path to this project folder.

### Line 31
```text
SAMPLE = ROOT / "sample_data"                   # demo images / wav / text
```
**What it does:** ഈ വരി: Folder holding demo images, audio, and text samples.

### Line 32
```text
OUT = ROOT / "output"                           # results, captures, reports
```
**What it does:** ഈ വരി: Folder where results, camera snaps, and mic clips are saved.

### Line 33
```text
CAMERA_CAPTURE = OUT / "camera_capture.png"     # last webcam still
```
**What it does:** ഈ വരി: Default filename for the last webcam photo.

### Line 34
```text
MIC_CAPTURE = OUT / "mic_capture.wav"           # last microphone clip
```
**What it does:** ഈ വരി: Default filename for the last microphone recording.

### Line 35
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 36
```text
# --- Load per-project settings from meta.json ---
```
**What it does:** ഈ വരി: Comment for humans: --- Load per-project settings from meta.json ---

### Line 37
```text
META = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
```
**What it does:** ഈ വരി: Dictionary loaded from meta.json (title, kind, labels...).

### Line 38
```text
LABELS = META.get("labels", [])                 # class names, e.g. happy/sad
```
**What it does:** ഈ വരി: List of class names this project can predict.

### Line 39
```text
DEMO_MAP = META.get("demo_map", {})             # kid-friendly label meanings
```
**What it does:** ഈ വരി: Kid-friendly meanings for each label.

### Line 40
```text
KIND = META.get("kind", "vision_class")         # which mini-app behavior
```
**What it does:** ഈ വരി: Which mini-app behavior to run (vision, audio, chatbot...).

### Line 41
```text
TITLE = META.get("title", "AI Project")
```
**What it does:** ഈ വരി: Human-readable project title shown at startup.

### Line 42
```text
SUMMARY = META.get("summary", "Beginner AI teaching demo.")
```
**What it does:** ഈ വരി: One-line kid meaning printed after a result.

### Line 43
```text
CONCEPT = META.get("concept", "AI basics")
```
**What it does:** ഈ വരി: Short concept phrase for the project theme.

### Line 44
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 45
```text
# --- Optional third-party packages (soft imports) ---
```
**What it does:** ഈ വരി: Comment for humans: --- Optional third-party packages (soft imports) ---

### Line 46
```text
try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 47
```text
    from PIL import Image, ImageDraw  # image load / simple drawing
```
**What it does:** ഈ വരി: Open images, resize them, and draw simple overlays (Pillow).

### Line 48
```text
except ImportError:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 49
```text
    Image = None
```
**What it does:** ഈ വരി: Program statement: `Image = None`

### Line 50
```text
    ImageDraw = None
```
**What it does:** ഈ വരി: Program statement: `ImageDraw = None`

### Line 51
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 52
```text
try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 53
```text
    import cv2  # OpenCV — real webcam
```
**What it does:** ഈ വരി: OpenCV library: open the webcam and grab live frames.

### Line 54
```text
except ImportError:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 55
```text
    cv2 = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `cv2 = None`

### Line 56
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 57
```text
try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 58
```text
    import numpy as np  # arrays for mic samples and camera conversion
```
**What it does:** ഈ വരി: Fast numeric arrays for audio samples and image conversion.

### Line 59
```text
except ImportError:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 60
```text
    np = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `np = None`

### Line 61
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 62
```text
try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 63
```text
    import sounddevice as sd  # live microphone recording
```
**What it does:** ഈ വരി: Record live audio from the computer microphone.

### Line 64
```text
except ImportError:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 65
```text
    sd = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `sd = None`

### Line 66
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 67
```text
try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 68
```text
    import speech_recognition as sr  # optional speech → text
```
**What it does:** ഈ വരി: Turn spoken words into text (speech-to-text).

### Line 69
```text
except ImportError:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 70
```text
    sr = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `sr = None`

### Line 71
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 72
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 73
```text
# Kinds that benefit from a live webcam still photo
```
**What it does:** ഈ വരി: Comment for humans: Kinds that benefit from a live webcam still photo

### Line 74
```text
VISION_KINDS = {
```
**What it does:** ഈ വരി: Set of project kinds that offer Camera live mode.

### Line 75
```text
    "vision_class",
```
**What it does:** ഈ വരി: Program statement: `"vision_class",`

### Line 76
```text
    "vision_gesture",
```
**What it does:** ഈ വരി: Program statement: `"vision_gesture",`

### Line 77
```text
    "vision_overlay",
```
**What it does:** ഈ വരി: Program statement: `"vision_overlay",`

### Line 78
```text
    "vision_count",
```
**What it does:** ഈ വരി: Program statement: `"vision_count",`

### Line 79
```text
    "vision_motion",
```
**What it does:** ഈ വരി: Program statement: `"vision_motion",`

### Line 80
```text
    "vision_measure",
```
**What it does:** ഈ വരി: Program statement: `"vision_measure",`

### Line 81
```text
    "vision_match",
```
**What it does:** ഈ വരി: Program statement: `"vision_match",`

### Line 82
```text
    "vision_match_db",
```
**What it does:** ഈ വരി: Program statement: `"vision_match_db",`

### Line 83
```text
    "tf_emotion",
```
**What it does:** ഈ വരി: Program statement: `"tf_emotion",`

### Line 84
```text
    "tf_sketch",
```
**What it does:** ഈ വരി: Program statement: `"tf_sketch",`

### Line 85
```text
    "music_gesture",
```
**What it does:** ഈ വരി: Program statement: `"music_gesture",`

### Line 86
```text
    "game_gesture",
```
**What it does:** ഈ വരി: Program statement: `"game_gesture",`

### Line 87
```text
}
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 88
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 89
```text
# Kinds that benefit from a live microphone clip
```
**What it does:** ഈ വരി: Comment for humans: Kinds that benefit from a live microphone clip

### Line 90
```text
AUDIO_KINDS = {
```
**What it does:** ഈ വരി: Set of project kinds that offer Mic record mode.

### Line 91
```text
    "audio_class",
```
**What it does:** ഈ വരി: Program statement: `"audio_class",`

### Line 92
```text
    "auth_voice",
```
**What it does:** ഈ വരി: Program statement: `"auth_voice",`

### Line 93
```text
}
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 94
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 95
```text
# Kinds that want spoken words turned into text (or typed fallback)
```
**What it does:** ഈ വരി: Comment for humans: Kinds that want spoken words turned into text (or typed fallback)

### Line 96
```text
SPEECH_TEXT_KINDS = {
```
**What it does:** ഈ വരി: Kinds that prefer speech-to-text (with type fallback).

### Line 97
```text
    "assistant",
```
**What it does:** ഈ വരി: Program statement: `"assistant",`

### Line 98
```text
    "translate",
```
**What it does:** ഈ വരി: Program statement: `"translate",`

### Line 99
```text
    "notepad",
```
**What it does:** ഈ വരി: Program statement: `"notepad",`

### Line 100
```text
    "command_sim",
```
**What it does:** ഈ വരി: Program statement: `"command_sim",`

### Line 101
```text
    "chatbot",
```
**What it does:** ഈ വരി: Program statement: `"chatbot",`

### Line 102
```text
    "qa",
```
**What it does:** ഈ വരി: Program statement: `"qa",`

### Line 103
```text
    "writing",
```
**What it does:** ഈ വരി: Program statement: `"writing",`

### Line 104
```text
    "text_class",
```
**What it does:** ഈ വരി: Program statement: `"text_class",`

### Line 105
```text
    "persona_chat",
```
**What it does:** ഈ വരി: Program statement: `"persona_chat",`

### Line 106
```text
    "tutor",
```
**What it does:** ഈ വരി: Program statement: `"tutor",`

### Line 107
```text
    "prompt_arena",
```
**What it does:** ഈ വരി: Program statement: `"prompt_arena",`

### Line 108
```text
    "health",
```
**What it does:** ഈ വരി: Program statement: `"health",`

### Line 109
```text
    "summarize",
```
**What it does:** ഈ വരി: Program statement: `"summarize",`

### Line 110
```text
}
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 111
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 112
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 113
```text
def ask(prompt: str) -> str:
```
**What it does:** ഈ വരി: Read one line of keyboard input and strip spaces.

### Line 114
```text
    """Read one line from the keyboard (stripped of spaces)."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 115
```text
    return input(prompt).strip()
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return input(prompt).strip()`

### Line 116
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 117
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 118
```text
def ensure_out() -> None:
```
**What it does:** ഈ വരി: Create the output/ folder so saves never fail for a missing directory.

### Line 119
```text
    """Create the output folder if it does not exist yet."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 120
```text
    OUT.mkdir(parents=True, exist_ok=True)
```
**What it does:** ഈ വരി: Step inside `ensure_out()`: `OUT.mkdir(parents=True, exist_ok=True)`

### Line 121
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 122
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 123
```text
def package_status() -> dict[str, bool]:
```
**What it does:** ഈ വരി: Check which optional live packages are installed.

### Line 124
```text
    """Report which optional live packages are installed."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 125
```text
    return {
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {`

### Line 126
```text
        "Pillow": Image is not None,
```
**What it does:** ഈ വരി: Step inside `package_status()`: `"Pillow": Image is not None,`

### Line 127
```text
        "OpenCV (camera)": cv2 is not None,
```
**What it does:** ഈ വരി: Step inside `package_status()`: `"OpenCV (camera)": cv2 is not None,`

### Line 128
```text
        "NumPy": np is not None,
```
**What it does:** ഈ വരി: Step inside `package_status()`: `"NumPy": np is not None,`

### Line 129
```text
        "sounddevice (mic)": sd is not None,
```
**What it does:** ഈ വരി: Step inside `package_status()`: `"sounddevice (mic)": sd is not None,`

### Line 130
```text
        "SpeechRecognition": sr is not None,
```
**What it does:** ഈ വരി: Step inside `package_status()`: `"SpeechRecognition": sr is not None,`

### Line 131
```text
    }
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 132
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 133
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 134
```text
def print_live_status() -> None:
```
**What it does:** ഈ വരി: Print a student-friendly checklist of live tools (camera/mic).

### Line 135
```text
    """Show students which live tools are ready."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 136
```text
    print("Live tools:")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Live tools:")`

### Line 137
```text
    for name, ok in package_status().items():
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for name, ok in package_status().items():`

### Line 138
```text
        print(f"  [{'OK' if ok else '--'}] {name}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"  [{'OK' if ok else '--'}] {name}")`

### Line 139
```text
    if cv2 is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if cv2 is None:`

### Line 140
```text
        print("  Tip: pip install opencv-python   → enables Camera mode")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("  Tip: pip install opencv-python   → enables Camera mode")`

### Line 141
```text
    if sd is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if sd is None:`

### Line 142
```text
        print("  Tip: pip install sounddevice numpy → enables Mic record")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("  Tip: pip install sounddevice numpy → enables Mic record")`

### Line 143
```text
    if sr is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if sr is None:`

### Line 144
```text
        print("  Tip: pip install SpeechRecognition → enables Speech-to-text")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("  Tip: pip install SpeechRecognition → enables Speech-to-text")`

### Line 145
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 146
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 147
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 148
```text
# Feature extractors (image / audio / text → small number dictionaries)
```
**What it does:** ഈ വരി: Comment for humans: Feature extractors (image / audio / text → small number dictionaries)

### Line 149
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 150
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 151
```text
def load_image_features(path: Path) -> dict:
```
**What it does:** ഈ വരി: Convert a picture into numbers (color, brightness, edges).

### Line 152
```text
    """Turn an image file into simple color/brightness/edge features."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 153
```text
    if Image is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if Image is None:`

### Line 154
```text
        # Fallback when Pillow is missing: fake numbers from the file name
```
**What it does:** ഈ വരി: Comment for humans: Fallback when Pillow is missing: fake numbers from the file name

### Line 155
```text
        seed = sum(path.name.encode()) % 100 / 100.0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `seed = sum(path.name.encode()) % 100 / 100.0`

### Line 156
```text
        return {"mean": seed, "r": seed, "g": seed * 0.8, "b": seed * 0.6, "edge": seed * 0.2}
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {"mean": seed, "r": seed, "g": seed * 0.8, "b": seed * 0.6, "edge": seed * 0.2}`

### Line 157
```text
    img = Image.open(path).convert("RGB").resize((32, 32))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `img = Image.open(path).convert("RGB").resize((32, 32))`

### Line 158
```text
    px = list(img.getdata())
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `px = list(img.getdata())`

### Line 159
```text
    n = max(1, len(px))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `n = max(1, len(px))`

### Line 160
```text
    r = sum(p[0] for p in px) / n / 255.0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `r = sum(p[0] for p in px) / n / 255.0`

### Line 161
```text
    g = sum(p[1] for p in px) / n / 255.0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `g = sum(p[1] for p in px) / n / 255.0`

### Line 162
```text
    b = sum(p[2] for p in px) / n / 255.0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `b = sum(p[2] for p in px) / n / 255.0`

### Line 163
```text
    gray = [(p[0] + p[1] + p[2]) / 3 / 255.0 for p in px]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `gray = [(p[0] + p[1] + p[2]) / 3 / 255.0 for p in px]`

### Line 164
```text
    mean = sum(gray) / n
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mean = sum(gray) / n`

### Line 165
```text
    edge = sum(abs(gray[i] - gray[i - 1]) for i in range(1, n)) / n
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `edge = sum(abs(gray[i] - gray[i - 1]) for i in range(1, n)) / n`

### Line 166
```text
    return {"mean": mean, "r": r, "g": g, "b": b, "edge": edge}
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {"mean": mean, "r": r, "g": g, "b": b, "edge": edge}`

### Line 167
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 168
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 169
```text
def load_audio_features(path: Path) -> dict:
```
**What it does:** ഈ വരി: Convert a WAV clip into loudness and rhythm-style numbers.

### Line 170
```text
    """Turn a WAV file into loudness / zero-crossing / band features."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 171
```text
    try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 172
```text
        with wave.open(str(path), "rb") as w:
```
**What it does:** ഈ വരി: Open a resource (file/mic) safely and close it automatically. `with wave.open(str(path), "rb") as w:`

### Line 173
```text
            frames = w.readframes(w.getnframes())
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `frames = w.readframes(w.getnframes())`

### Line 174
```text
            n = len(frames) // 2
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `n = len(frames) // 2`

### Line 175
```text
            if n <= 0:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if n <= 0:`

### Line 176
```text
                return {"mean": 0.0, "zcr": 0.0, "low": 0.0, "high": 0.0}
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {"mean": 0.0, "zcr": 0.0, "low": 0.0, "high": 0.0}`

### Line 177
```text
            samples = struct.unpack("<" + "h" * n, frames)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `samples = struct.unpack("<" + "h" * n, frames)`

### Line 178
```text
            vals = [abs(s) / 32768.0 for s in samples] or [0.0]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `vals = [abs(s) / 32768.0 for s in samples] or [0.0]`

### Line 179
```text
            mean = sum(vals) / len(vals)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mean = sum(vals) / len(vals)`

### Line 180
```text
            zc = sum(
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `zc = sum(`

### Line 181
```text
                1
```
**What it does:** ഈ വരി: Step inside `load_audio_features()`: `1`

### Line 182
```text
                for i in range(1, len(samples))
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i in range(1, len(samples))`

### Line 183
```text
                if (samples[i - 1] >= 0) != (samples[i] >= 0)
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if (samples[i - 1] >= 0) != (samples[i] >= 0)`

### Line 184
```text
            )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 185
```text
            zcr = zc / max(1, len(samples))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `zcr = zc / max(1, len(samples))`

### Line 186
```text
            half = max(1, len(vals) // 2)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `half = max(1, len(vals) // 2)`

### Line 187
```text
            low = sum(vals[:half]) / half
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `low = sum(vals[:half]) / half`

### Line 188
```text
            high = sum(vals[half:]) / max(1, len(vals) - half)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `high = sum(vals[half:]) / max(1, len(vals) - half)`

### Line 189
```text
            return {"mean": mean, "zcr": zcr, "low": low, "high": high}
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {"mean": mean, "zcr": zcr, "low": low, "high": high}`

### Line 190
```text
    except Exception:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 191
```text
        return {"mean": 0.1, "zcr": 0.1, "low": 0.1, "high": 0.1}
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {"mean": 0.1, "zcr": 0.1, "low": 0.1, "high": 0.1}`

### Line 192
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 193
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 194
```text
def text_features(text: str) -> dict:
```
**What it does:** ഈ വരി: Count happy/sad/spam/school words as simple text features.

### Line 195
```text
    """Turn free text into simple word-bucket scores (happy/sad/spam/school)."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 196
```text
    words = text.lower().split()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `words = text.lower().split()`

### Line 197
```text
    n = max(1, len(words))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `n = max(1, len(words))`

### Line 198
```text
    happy = {"happy", "love", "great", "amazing", "good", "smile", "joy"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `happy = {"happy", "love", "great", "amazing", "good", "smile", "joy"}`

### Line 199
```text
    sad = {"sad", "bad", "worst", "hate", "terrible", "cry", "angry"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `sad = {"sad", "bad", "worst", "hate", "terrible", "cry", "angry"}`

### Line 200
```text
    spam = {"free", "win", "prize", "click", "offer", "buy", "urgent"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `spam = {"free", "win", "prize", "click", "offer", "buy", "urgent"}`

### Line 201
```text
    school = {"school", "exam", "class", "teacher", "holiday", "timing", "bell"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `school = {"school", "exam", "class", "teacher", "holiday", "timing", "bell"}`

### Line 202
```text
    return {
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {`

### Line 203
```text
        "len": min(1.0, len(words) / 50.0),
```
**What it does:** ഈ വരി: Step inside `text_features()`: `"len": min(1.0, len(words) / 50.0),`

### Line 204
```text
        "happy": sum(w in happy for w in words) / n,
```
**What it does:** ഈ വരി: Step inside `text_features()`: `"happy": sum(w in happy for w in words) / n,`

### Line 205
```text
        "sad": sum(w in sad for w in words) / n,
```
**What it does:** ഈ വരി: Step inside `text_features()`: `"sad": sum(w in sad for w in words) / n,`

### Line 206
```text
        "spam": sum(w in spam for w in words) / n,
```
**What it does:** ഈ വരി: Step inside `text_features()`: `"spam": sum(w in spam for w in words) / n,`

### Line 207
```text
        "school": sum(w in school for w in words) / n,
```
**What it does:** ഈ വരി: Step inside `text_features()`: `"school": sum(w in school for w in words) / n,`

### Line 208
```text
    }
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 209
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 210
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 211
```text
def feat_dist(a: dict, b: dict) -> float:
```
**What it does:** ഈ വരി: Measure how different two feature dictionaries are (Euclidean distance).

### Line 212
```text
    """Euclidean distance between two feature dictionaries."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 213
```text
    keys = sorted(set(a) | set(b))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `keys = sorted(set(a) | set(b))`

### Line 214
```text
    return math.sqrt(sum((a.get(k, 0.0) - b.get(k, 0.0)) ** 2 for k in keys))
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return math.sqrt(sum((a.get(k, 0.0) - b.get(k, 0.0)) ** 2 for k in keys))`

### Line 215
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 216
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 217
```text
def collect_training():
```
**What it does:** ഈ വരി: Load every labeled sample from sample_data/<label>/.

### Line 218
```text
    """Load every labeled sample under sample_data/<label>/."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 219
```text
    rows = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `rows = []`

### Line 220
```text
    for lab in LABELS:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for lab in LABELS:`

### Line 221
```text
        folder = SAMPLE / lab
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `folder = SAMPLE / lab`

### Line 222
```text
        if not folder.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not folder.exists():`

### Line 223
```text
            continue
```
**What it does:** ഈ വരി: Skip the rest of this loop body and go to the next item.

### Line 224
```text
        for path in sorted(folder.glob("*")):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for path in sorted(folder.glob("*")):`

### Line 225
```text
            suf = path.suffix.lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `suf = path.suffix.lower()`

### Line 226
```text
            if suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:`

### Line 227
```text
                rows.append((lab, load_image_features(path), path))
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `rows.append((lab, load_image_features(path), path))`

### Line 228
```text
            elif suf == ".wav":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif suf == ".wav":`

### Line 229
```text
                rows.append((lab, load_audio_features(path), path))
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `rows.append((lab, load_audio_features(path), path))`

### Line 230
```text
            elif suf in {".txt", ".md", ".csv"}:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif suf in {".txt", ".md", ".csv"}:`

### Line 231
```text
                rows.append(
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `rows.append(`

### Line 232
```text
                    (
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `(`

### Line 233
```text
                        lab,
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `lab,`

### Line 234
```text
                        text_features(path.read_text(encoding="utf-8", errors="ignore")),
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `text_features(path.read_text(encoding="utf-8", errors="ignore")),`

### Line 235
```text
                        path,
```
**What it does:** ഈ വരി: Step inside `collect_training()`: `path,`

### Line 236
```text
                    )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 237
```text
                )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 238
```text
    return rows
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return rows`

### Line 239
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 240
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 241
```text
def classify(features, training):
```
**What it does:** ഈ വരി: Pick the nearest training sample’s label (beginner k-NN style).

### Line 242
```text
    """Nearest-neighbor label + confidence (teaching-friendly, not production AI)."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 243
```text
    if not training:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not training:`

### Line 244
```text
        if features.get("spam", 0) > 0.05 and "spam" in LABELS:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if features.get("spam", 0) > 0.05 and "spam" in LABELS:`

### Line 245
```text
            return "spam", 0.6, "rule"
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return "spam", 0.6, "rule"`

### Line 246
```text
        if features.get("sad", 0) > features.get("happy", 0) and "sad" in LABELS:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if features.get("sad", 0) > features.get("happy", 0) and "sad" in LABELS:`

### Line 247
```text
            return "sad", 0.6, "rule"
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return "sad", 0.6, "rule"`

### Line 248
```text
        return (LABELS[0] if LABELS else "unknown"), 0.55, "rule"
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return (LABELS[0] if LABELS else "unknown"), 0.55, "rule"`

### Line 249
```text
    best_lab, best_d, best_name, second = "unknown", 1e9, "", 1e9
```
**What it does:** ഈ വരി: Step inside `classify()`: `best_lab, best_d, best_name, second = "unknown", 1e9, "", 1e9`

### Line 250
```text
    for lab, feats, path in training:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for lab, feats, path in training:`

### Line 251
```text
        d = feat_dist(features, feats)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `d = feat_dist(features, feats)`

### Line 252
```text
        if d < best_d:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if d < best_d:`

### Line 253
```text
            second = best_d
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `second = best_d`

### Line 254
```text
            best_d, best_lab, best_name = d, lab, path.name
```
**What it does:** ഈ വരി: Step inside `classify()`: `best_d, best_lab, best_name = d, lab, path.name`

### Line 255
```text
        elif d < second:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif d < second:`

### Line 256
```text
            second = d
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `second = d`

### Line 257
```text
    conf = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `conf = (`

### Line 258
```text
        0.99
```
**What it does:** ഈ വരി: Step inside `classify()`: `0.99`

### Line 259
```text
        if best_d <= 1e-12
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if best_d <= 1e-12`

### Line 260
```text
        else max(0.55, min(0.99, second / (best_d + second + 1e-9)))
```
**What it does:** ഈ വരി: Step inside `classify()`: `else max(0.55, min(0.99, second / (best_d + second + 1e-9)))`

### Line 261
```text
    )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 262
```text
    return best_lab, conf, best_name
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return best_lab, conf, best_name`

### Line 263
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 264
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 265
```text
def tiny_net_scores(features):
```
**What it does:** ഈ വരി: Fake a tiny neural net for TensorFlow-themed teaching projects.

### Line 266
```text
    """Tiny fake 'neural net' scores for TensorFlow-themed teaching projects."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 267
```text
    vec = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `vec = [`

### Line 268
```text
        features.get(k, 0.0)
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `features.get(k, 0.0)`

### Line 269
```text
        for k in (
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for k in (`

### Line 270
```text
            "mean", "r", "g", "b", "edge", "zcr", "low", "high",
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `"mean", "r", "g", "b", "edge", "zcr", "low", "high",`

### Line 271
```text
            "happy", "sad", "spam", "school", "len",
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `"happy", "sad", "spam", "school", "len",`

### Line 272
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 273
```text
    ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 274
```text
    while len(vec) < 13:
```
**What it does:** ഈ വരി: Loop: keep repeating until the condition becomes false. `while len(vec) < 13:`

### Line 275
```text
        vec.append(0.0)
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `vec.append(0.0)`

### Line 276
```text
    scores = {}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `scores = {}`

### Line 277
```text
    for i, lab in enumerate(LABELS):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i, lab in enumerate(LABELS):`

### Line 278
```text
        random.seed(100 + i)
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `random.seed(100 + i)`

### Line 279
```text
        w = [random.uniform(-1, 1) for _ in vec]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `w = [random.uniform(-1, 1) for _ in vec]`

### Line 280
```text
        bias = (sum(ord(c) for c in lab) % 7) / 10.0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `bias = (sum(ord(c) for c in lab) % 7) / 10.0`

### Line 281
```text
        scores[lab] = sum(a * b for a, b in zip(vec, w)) + bias
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores[lab] = sum(a * b for a, b in zip(vec, w)) + bias`

### Line 282
```text
    if "angry" in scores and features.get("r", 0) > 0.45:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "angry" in scores and features.get("r", 0) > 0.45:`

### Line 283
```text
        scores["angry"] += 0.5
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores["angry"] += 0.5`

### Line 284
```text
    if "sad" in scores and features.get("b", 0) > 0.4:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "sad" in scores and features.get("b", 0) > 0.4:`

### Line 285
```text
        scores["sad"] += 0.4
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores["sad"] += 0.4`

### Line 286
```text
    if "calm" in scores and features.get("g", 0) > 0.4:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "calm" in scores and features.get("g", 0) > 0.4:`

### Line 287
```text
        scores["calm"] += 0.4
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores["calm"] += 0.4`

### Line 288
```text
    if "happy" in scores and features.get("mean", 0) > 0.55:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "happy" in scores and features.get("mean", 0) > 0.55:`

### Line 289
```text
        scores["happy"] += 0.35
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores["happy"] += 0.35`

### Line 290
```text
    if "star" in scores and features.get("mean", 0) > 0.5:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "star" in scores and features.get("mean", 0) > 0.5:`

### Line 291
```text
        scores["star"] += 0.2
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores["star"] += 0.2`

### Line 292
```text
    if "car" in scores and features.get("edge", 0) > 0.08:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "car" in scores and features.get("edge", 0) > 0.08:`

### Line 293
```text
        scores["car"] += 0.15
```
**What it does:** ഈ വരി: Step inside `tiny_net_scores()`: `scores["car"] += 0.15`

### Line 294
```text
    return scores
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return scores`

### Line 295
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 296
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 297
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 298
```text
# LIVE: webcam capture (OpenCV)
```
**What it does:** ഈ വരി: Comment for humans: LIVE: webcam capture (OpenCV)

### Line 299
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 300
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 301
```text
def open_camera():
```
**What it does:** ഈ വരി: Try Windows camera backends until a webcam actually gives frames.

### Line 302
```text
    """Try several Windows camera backends until one gives frames."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 303
```text
    if cv2 is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if cv2 is None:`

### Line 304
```text
        raise RuntimeError(
```
**What it does:** ഈ വരി: Stop with an error message so the caller can show a friendly tip. `raise RuntimeError(`

### Line 305
```text
            "OpenCV is not installed. Run:\n"
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `"OpenCV is not installed. Run:\n"`

### Line 306
```text
            "  python -m pip install opencv-python"
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `"  python -m pip install opencv-python"`

### Line 307
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 308
```text
    backends = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `backends = []`

### Line 309
```text
    if hasattr(cv2, "CAP_DSHOW"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if hasattr(cv2, "CAP_DSHOW"):`

### Line 310
```text
        backends.append(("DSHOW", cv2.CAP_DSHOW))
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `backends.append(("DSHOW", cv2.CAP_DSHOW))`

### Line 311
```text
    if hasattr(cv2, "CAP_MSMF"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if hasattr(cv2, "CAP_MSMF"):`

### Line 312
```text
        backends.append(("MSMF", cv2.CAP_MSMF))
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `backends.append(("MSMF", cv2.CAP_MSMF))`

### Line 313
```text
    backends.append(("ANY", cv2.CAP_ANY))
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `backends.append(("ANY", cv2.CAP_ANY))`

### Line 314
```text
    tried = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `tried = []`

### Line 315
```text
    for name, backend in backends:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for name, backend in backends:`

### Line 316
```text
        for index in (0, 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for index in (0, 1):`

### Line 317
```text
            cap = cv2.VideoCapture(index, backend)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `cap = cv2.VideoCapture(index, backend)`

### Line 318
```text
            if cap is not None and cap.isOpened():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if cap is not None and cap.isOpened():`

### Line 319
```text
                ok, frame = cap.read()
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `ok, frame = cap.read()`

### Line 320
```text
                if ok and frame is not None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if ok and frame is not None:`

### Line 321
```text
                    return cv2, cap, f"{name}:index{index}"
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return cv2, cap, f"{name}:index{index}"`

### Line 322
```text
                cap.release()
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `cap.release()`

### Line 323
```text
            tried.append(f"{name}:{index}")
```
**What it does:** ഈ വരി: Step inside `open_camera()`: `tried.append(f"{name}:{index}")`

### Line 324
```text
    raise RuntimeError("Could not open webcam. Tried: " + "; ".join(tried))
```
**What it does:** ഈ വരി: Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("Could not open webcam. Tried: " + "; ".join(tried))`

### Line 325
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 326
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 327
```text
def capture_from_camera(prompt: str = "SPACE=snap  Q=quit") -> Path:
```
**What it does:** ഈ വരി: Show a live preview, snap a photo, save output/camera_capture.png.

### Line 328
```text
    """Open the webcam, let the user snap a photo, save PNG under output/."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 329
```text
    cv2_mod, cap, opened_as = open_camera()
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod, cap, opened_as = open_camera()`

### Line 330
```text
    ensure_out()
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `ensure_out()`

### Line 331
```text
    print("Camera opened:", opened_as)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera opened:", opened_as)`

### Line 332
```text
    print(prompt)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(prompt)`

### Line 333
```text
    print("Look at the camera. Press SPACE in the preview window (or wait 5s).")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Look at the camera. Press SPACE in the preview window (or wait 5s).")`

### Line 334
```text
    window = "AI Portfolio Camera"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `window = "AI Portfolio Camera"`

### Line 335
```text
    frame = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `frame = None`

### Line 336
```text
    use_gui = True
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `use_gui = True`

### Line 337
```text
    try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 338
```text
        cv2_mod.namedWindow(window, cv2_mod.WINDOW_NORMAL)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.namedWindow(window, cv2_mod.WINDOW_NORMAL)`

### Line 339
```text
        cv2_mod.resizeWindow(window, 720, 540)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.resizeWindow(window, 720, 540)`

### Line 340
```text
    except Exception:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 341
```text
        use_gui = False
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `use_gui = False`

### Line 342
```text
        print("Preview window unavailable. Auto-capture in 3 seconds...")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Preview window unavailable. Auto-capture in 3 seconds...")`

### Line 343
```text
        time.sleep(3)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `time.sleep(3)`

### Line 344
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 345
```text
    start = time.time()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `start = time.time()`

### Line 346
```text
    try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 347
```text
        while True:
```
**What it does:** ഈ വരി: Loop: keep repeating until the condition becomes false. `while True:`

### Line 348
```text
            ok, img = cap.read()
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `ok, img = cap.read()`

### Line 349
```text
            if not ok or img is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not ok or img is None:`

### Line 350
```text
                if time.time() - start > 4:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if time.time() - start > 4:`

### Line 351
```text
                    raise RuntimeError("Camera opened but no frames arrived.")
```
**What it does:** ഈ വരി: Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("Camera opened but no frames arrived.")`

### Line 352
```text
                continue
```
**What it does:** ഈ വരി: Skip the rest of this loop body and go to the next item.

### Line 353
```text
            display = img.copy()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `display = img.copy()`

### Line 354
```text
            h, w = display.shape[:2]
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `h, w = display.shape[:2]`

### Line 355
```text
            # Guide box — center region where the subject should be
```
**What it does:** ഈ വരി: Comment for humans: Guide box — center region where the subject should be

### Line 356
```text
            x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)`

### Line 357
```text
            cv2_mod.rectangle(display, (x0, y0), (x1, y1), (0, 255, 0), 2)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.rectangle(display, (x0, y0), (x1, y1), (0, 255, 0), 2)`

### Line 358
```text
            cv2_mod.putText(
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.putText(`

### Line 359
```text
                display,
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `display,`

### Line 360
```text
                prompt[:40],
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `prompt[:40],`

### Line 361
```text
                (20, 30),
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `(20, 30),`

### Line 362
```text
                cv2_mod.FONT_HERSHEY_SIMPLEX,
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.FONT_HERSHEY_SIMPLEX,`

### Line 363
```text
                0.7,
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `0.7,`

### Line 364
```text
                (0, 255, 0),
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `(0, 255, 0),`

### Line 365
```text
                2,
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `2,`

### Line 366
```text
            )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 367
```text
            if use_gui:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if use_gui:`

### Line 368
```text
                cv2_mod.imshow(window, display)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.imshow(window, display)`

### Line 369
```text
                key = cv2_mod.waitKey(1) & 0xFF
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `key = cv2_mod.waitKey(1) & 0xFF`

### Line 370
```text
                if key in (ord(" "), 13):  # space or enter
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if key in (ord(" "), 13):  # space or enter`

### Line 371
```text
                    frame = img
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `frame = img`

### Line 372
```text
                    break
```
**What it does:** ഈ വരി: Leave the nearest loop immediately.

### Line 373
```text
                if key in (ord("q"), 27):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if key in (ord("q"), 27):`

### Line 374
```text
                    raise RuntimeError("Camera capture cancelled.")
```
**What it does:** ഈ വരി: Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("Camera capture cancelled.")`

### Line 375
```text
            else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 376
```text
                frame = img
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `frame = img`

### Line 377
```text
                break
```
**What it does:** ഈ വരി: Leave the nearest loop immediately.

### Line 378
```text
            # Safety auto-snap after 12 seconds so demos never hang forever
```
**What it does:** ഈ വരി: Comment for humans: Safety auto-snap after 12 seconds so demos never hang forever

### Line 379
```text
            if time.time() - start > 12:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if time.time() - start > 12:`

### Line 380
```text
                frame = img
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `frame = img`

### Line 381
```text
                print("Auto-snapped after timeout.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Auto-snapped after timeout.")`

### Line 382
```text
                break
```
**What it does:** ഈ വരി: Leave the nearest loop immediately.

### Line 383
```text
    finally:
```
**What it does:** ഈ വരി: Always run this cleanup (close camera windows) even if an error happened.

### Line 384
```text
        cap.release()
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cap.release()`

### Line 385
```text
        if use_gui:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if use_gui:`

### Line 386
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 387
```text
                cv2_mod.destroyWindow(window)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.destroyWindow(window)`

### Line 388
```text
            except Exception:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 389
```text
                pass
```
**What it does:** ഈ വരി: Do nothing placeholder (keeps syntax valid).

### Line 390
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 391
```text
                cv2_mod.destroyAllWindows()
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.destroyAllWindows()`

### Line 392
```text
            except Exception:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 393
```text
                pass
```
**What it does:** ഈ വരി: Do nothing placeholder (keeps syntax valid).

### Line 394
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 395
```text
    if frame is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if frame is None:`

### Line 396
```text
        raise RuntimeError("No camera frame captured.")
```
**What it does:** ഈ വരി: Stop with an error message so the caller can show a friendly tip. `raise RuntimeError("No camera frame captured.")`

### Line 397
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 398
```text
    # Crop to the guide box and convert BGR → RGB for Pillow / PNG
```
**What it does:** ഈ വരി: Comment for humans: Crop to the guide box and convert BGR → RGB for Pillow / PNG

### Line 399
```text
    h, w = frame.shape[:2]
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `h, w = frame.shape[:2]`

### Line 400
```text
    x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `x0, y0, x1, y1 = int(w * 0.2), int(h * 0.15), int(w * 0.8), int(h * 0.85)`

### Line 401
```text
    crop = frame[y0:y1, x0:x1]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `crop = frame[y0:y1, x0:x1]`

### Line 402
```text
    rgb = cv2_mod.cvtColor(crop, cv2_mod.COLOR_BGR2RGB)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `rgb = cv2_mod.cvtColor(crop, cv2_mod.COLOR_BGR2RGB)`

### Line 403
```text
    if Image is not None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if Image is not None:`

### Line 404
```text
        Image.fromarray(rgb).save(CAMERA_CAPTURE)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `Image.fromarray(rgb).save(CAMERA_CAPTURE)`

### Line 405
```text
    else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 406
```text
        # Save with OpenCV if Pillow missing
```
**What it does:** ഈ വരി: Comment for humans: Save with OpenCV if Pillow missing

### Line 407
```text
        cv2_mod.imwrite(str(CAMERA_CAPTURE), crop)
```
**What it does:** ഈ വരി: Step inside `capture_from_camera()`: `cv2_mod.imwrite(str(CAMERA_CAPTURE), crop)`

### Line 408
```text
    print("Camera photo saved:", CAMERA_CAPTURE)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera photo saved:", CAMERA_CAPTURE)`

### Line 409
```text
    return CAMERA_CAPTURE
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return CAMERA_CAPTURE`

### Line 410
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 411
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 412
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 413
```text
# LIVE: microphone record + optional speech-to-text
```
**What it does:** ഈ വരി: Comment for humans: LIVE: microphone record + optional speech-to-text

### Line 414
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 415
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 416
```text
def record_microphone(seconds: float = 3.0, path: Path | None = None) -> Path:
```
**What it does:** ഈ വരി: Record a few seconds from the mic into output/mic_capture.wav.

### Line 417
```text
    """Record mono 16-bit WAV from the default microphone."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 418
```text
    if sd is None or np is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if sd is None or np is None:`

### Line 419
```text
        raise RuntimeError(
```
**What it does:** ഈ വരി: Stop with an error message so the caller can show a friendly tip. `raise RuntimeError(`

### Line 420
```text
            "Microphone packages missing. Run:\n"
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `"Microphone packages missing. Run:\n"`

### Line 421
```text
            "  python -m pip install sounddevice numpy"
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `"  python -m pip install sounddevice numpy"`

### Line 422
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 423
```text
    ensure_out()
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `ensure_out()`

### Line 424
```text
    out = path or MIC_CAPTURE
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `out = path or MIC_CAPTURE`

### Line 425
```text
    sample_rate = 16000
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `sample_rate = 16000`

### Line 426
```text
    print(f"Recording {seconds:.1f}s from microphone... Speak now!")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"Recording {seconds:.1f}s from microphone... Speak now!")`

### Line 427
```text
    audio = sd.rec(
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `audio = sd.rec(`

### Line 428
```text
        int(seconds * sample_rate),
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `int(seconds * sample_rate),`

### Line 429
```text
        samplerate=sample_rate,
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `samplerate=sample_rate,`

### Line 430
```text
        channels=1,
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `channels=1,`

### Line 431
```text
        dtype="float32",
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `dtype="float32",`

### Line 432
```text
    )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 433
```text
    sd.wait()
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `sd.wait()`

### Line 434
```text
    # Convert float -1..1 to int16 PCM and write a standard WAV
```
**What it does:** ഈ വരി: Comment for humans: Convert float -1..1 to int16 PCM and write a standard WAV

### Line 435
```text
    pcm = np.clip(audio.flatten(), -1.0, 1.0)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `pcm = np.clip(audio.flatten(), -1.0, 1.0)`

### Line 436
```text
    pcm_i16 = (pcm * 32767.0).astype(np.int16)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `pcm_i16 = (pcm * 32767.0).astype(np.int16)`

### Line 437
```text
    with wave.open(str(out), "wb") as w:
```
**What it does:** ഈ വരി: Open a resource (file/mic) safely and close it automatically. `with wave.open(str(out), "wb") as w:`

### Line 438
```text
        w.setnchannels(1)
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `w.setnchannels(1)`

### Line 439
```text
        w.setsampwidth(2)
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `w.setsampwidth(2)`

### Line 440
```text
        w.setframerate(sample_rate)
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `w.setframerate(sample_rate)`

### Line 441
```text
        w.writeframes(pcm_i16.tobytes())
```
**What it does:** ഈ വരി: Step inside `record_microphone()`: `w.writeframes(pcm_i16.tobytes())`

### Line 442
```text
    print("Mic clip saved:", out)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Mic clip saved:", out)`

### Line 443
```text
    return out
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return out`

### Line 444
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 445
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 446
```text
def speech_to_text(seconds: float = 4.0) -> str:
```
**What it does:** ഈ വരി: Listen with the mic and convert speech to text (or type as fallback).

### Line 447
```text
    """Listen on the mic and return recognized text (Google web API if online).
```
**What it does:** ഈ വരി: Start of a documentation string (explains the file or function).

### Line 448
```text
 
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 449
```text
    Falls back to typed input if SpeechRecognition/mic is unavailable.
```
**What it does:** ഈ വരി: Continuation of the documentation string (still comments for humans, not run as code).

### Line 450
```text
    """
```
**What it does:** ഈ വരി: End of the documentation string.

### Line 451
```text
    if sr is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if sr is None:`

### Line 452
```text
        print("SpeechRecognition not installed — type instead.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("SpeechRecognition not installed — type instead.")`

### Line 453
```text
        print("  pip install SpeechRecognition")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("  pip install SpeechRecognition")`

### Line 454
```text
        return ask("Type what you would say: ")
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return ask("Type what you would say: ")`

### Line 455
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 456
```text
    recognizer = sr.Recognizer()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `recognizer = sr.Recognizer()`

### Line 457
```text
    try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 458
```text
        with sr.Microphone() as source:
```
**What it does:** ഈ വരി: Open a resource (file/mic) safely and close it automatically. `with sr.Microphone() as source:`

### Line 459
```text
            print(f"Listening (~{seconds:.0f}s)... Speak clearly.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"Listening (~{seconds:.0f}s)... Speak clearly.")`

### Line 460
```text
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
```
**What it does:** ഈ വരി: Step inside `speech_to_text()`: `recognizer.adjust_for_ambient_noise(source, duration=0.4)`

### Line 461
```text
            audio = recognizer.listen(source, timeout=seconds + 2, phrase_time_limit=seconds)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `audio = recognizer.listen(source, timeout=seconds + 2, phrase_time_limit=seconds)`

### Line 462
```text
        try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 463
```text
            text = recognizer.recognize_google(audio)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = recognizer.recognize_google(audio)`

### Line 464
```text
            print("Heard:", text)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Heard:", text)`

### Line 465
```text
            return text
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return text`

### Line 466
```text
        except sr.UnknownValueError:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 467
```text
            print("Could not understand audio.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Could not understand audio.")`

### Line 468
```text
            return ask("Type what you said: ")
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return ask("Type what you said: ")`

### Line 469
```text
        except sr.RequestError as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 470
```text
            print("Speech service error:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Speech service error:", exc)`

### Line 471
```text
            return ask("Type what you said: ")
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return ask("Type what you said: ")`

### Line 472
```text
    except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 473
```text
        # Microphone access often needs PyAudio; offer record+type path
```
**What it does:** ഈ വരി: Comment for humans: Microphone access often needs PyAudio; offer record+type path

### Line 474
```text
        print("Live speech failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Live speech failed:", exc)`

### Line 475
```text
        print("Tip: pip install SpeechRecognition pyaudio   (or type below)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Tip: pip install SpeechRecognition pyaudio   (or type below)")`

### Line 476
```text
        try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 477
```text
            # Still capture a WAV for feature-based projects
```
**What it does:** ഈ വരി: Comment for humans: Still capture a WAV for feature-based projects

### Line 478
```text
            record_microphone(seconds=min(3.0, seconds))
```
**What it does:** ഈ വരി: Step inside `speech_to_text()`: `record_microphone(seconds=min(3.0, seconds))`

### Line 479
```text
        except Exception:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 480
```text
            pass
```
**What it does:** ഈ വരി: Do nothing placeholder (keeps syntax valid).

### Line 481
```text
        return ask("Type what you would say: ")
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return ask("Type what you would say: ")`

### Line 482
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 483
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 484
```text
def pick_sample(training):
```
**What it does:** ഈ വരി: Let the student choose a numbered demo sample.

### Line 485
```text
    """Let the user choose a numbered demo sample."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 486
```text
    if not training:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not training:`

### Line 487
```text
        print("No samples. Run: python generate_samples.py")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("No samples. Run: python generate_samples.py")`

### Line 488
```text
        return None
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return None`

### Line 489
```text
    for i, (_, _, path) in enumerate(training, 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i, (_, _, path) in enumerate(training, 1):`

### Line 490
```text
        print(f"  {i}) {path.name}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"  {i}) {path.name}")`

### Line 491
```text
    raw = ask("Sample number: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `raw = ask("Sample number: ")`

### Line 492
```text
    if raw.isdigit() and 1 <= int(raw) <= len(training):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if raw.isdigit() and 1 <= int(raw) <= len(training):`

### Line 493
```text
        return training[int(raw) - 1]
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return training[int(raw) - 1]`

### Line 494
```text
    return training[0]
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return training[0]`

### Line 495
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 496
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 497
```text
def save_result(source, lab, conf):
```
**What it does:** ഈ വരി: Write the last prediction into output/last_result.csv.

### Line 498
```text
    """Write the last prediction to output/last_result.csv."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 499
```text
    ensure_out()
```
**What it does:** ഈ വരി: Step inside `save_result()`: `ensure_out()`

### Line 500
```text
    with (OUT / "last_result.csv").open("w", newline="", encoding="utf-8") as f:
```
**What it does:** ഈ വരി: Open a resource (file/mic) safely and close it automatically. `with (OUT / "last_result.csv").open("w", newline="", encoding="utf-8") as f:`

### Line 501
```text
        w = csv.writer(f)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `w = csv.writer(f)`

### Line 502
```text
        w.writerow(["source", "label", "confidence"])
```
**What it does:** ഈ വരി: Step inside `save_result()`: `w.writerow(["source", "label", "confidence"])`

### Line 503
```text
        w.writerow([source, lab, conf])
```
**What it does:** ഈ വരി: Step inside `save_result()`: `w.writerow([source, lab, conf])`

### Line 504
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 505
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 506
```text
def print_result(source, lab, conf, nearest, features):
```
**What it does:** ഈ വരി: Pretty-print the prediction, confidence, meaning, and features.

### Line 507
```text
    """Shared pretty printer for classification results."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 508
```text
    print("")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("")`

### Line 509
```text
    print("RESULT")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("RESULT")`

### Line 510
```text
    print("------")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("------")`

### Line 511
```text
    print("Source:", source)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Source:", source)`

### Line 512
```text
    print("Prediction:", lab)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Prediction:", lab)`

### Line 513
```text
    print(f"Confidence: {conf:.0%}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"Confidence: {conf:.0%}")`

### Line 514
```text
    print("Detail:", nearest)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Detail:", nearest)`

### Line 515
```text
    print("Meaning:", DEMO_MAP.get(lab, lab))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Meaning:", DEMO_MAP.get(lab, lab))`

### Line 516
```text
    print("Features:", features)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Features:", features)`

### Line 517
```text
    save_result(source, lab, conf)
```
**What it does:** ഈ വരി: Step inside `print_result()`: `save_result(source, lab, conf)`

### Line 518
```text
    print("Kid meaning:", SUMMARY)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning:", SUMMARY)`

### Line 519
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 520
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 521
```text
def classify_path_or_features(path: Path | None, features: dict | None, training, source: str):
```
**What it does:** ഈ വരി: Run classification on a file path or ready-made features.

### Line 522
```text
    """Classify either a media path or ready-made features and print RESULT."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 523
```text
    if features is None and path is not None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if features is None and path is not None:`

### Line 524
```text
        suf = path.suffix.lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `suf = path.suffix.lower()`

### Line 525
```text
        if suf == ".wav":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if suf == ".wav":`

### Line 526
```text
            features = load_audio_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = load_audio_features(path)`

### Line 527
```text
        elif suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif suf in {".png", ".jpg", ".jpeg", ".bmp", ".webp"}:`

### Line 528
```text
            features = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = load_image_features(path)`

### Line 529
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 530
```text
            features = text_features(path.read_text(encoding="utf-8", errors="ignore"))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = text_features(path.read_text(encoding="utf-8", errors="ignore"))`

### Line 531
```text
    if features is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if features is None:`

### Line 532
```text
        features = {}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = {}`

### Line 533
```text
    if KIND in ("tf_emotion", "tf_sketch"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if KIND in ("tf_emotion", "tf_sketch"):`

### Line 534
```text
        scores = tiny_net_scores(features)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `scores = tiny_net_scores(features)`

### Line 535
```text
        lab = max(scores, key=scores.get)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = max(scores, key=scores.get)`

### Line 536
```text
        m = max(scores.values())
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `m = max(scores.values())`

### Line 537
```text
        exps = {k: math.exp(v - m) for k, v in scores.items()}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `exps = {k: math.exp(v - m) for k, v in scores.items()}`

### Line 538
```text
        conf = exps[lab] / max(1e-9, sum(exps.values()))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `conf = exps[lab] / max(1e-9, sum(exps.values()))`

### Line 539
```text
        nearest = "tiny-net"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `nearest = "tiny-net"`

### Line 540
```text
        print("Scores:", {k: round(v, 3) for k, v in scores.items()})
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Scores:", {k: round(v, 3) for k, v in scores.items()})`

### Line 541
```text
    else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 542
```text
        lab, conf, nearest = classify(features, training)
```
**What it does:** ഈ വരി: Step inside `classify_path_or_features()`: `lab, conf, nearest = classify(features, training)`

### Line 543
```text
    print_result(source, lab, conf, nearest, features)
```
**What it does:** ഈ വരി: Step inside `classify_path_or_features()`: `print_result(source, lab, conf, nearest, features)`

### Line 544
```text
    return lab, conf
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return lab, conf`

### Line 545
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 546
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 547
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 548
```text
# Portfolio checklist mini-app
```
**What it does:** ഈ വരി: Comment for humans: Portfolio checklist mini-app

### Line 549
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 550
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 551
```text
def run_portfolio():
```
**What it does:** ഈ വരി: Interactive checklist for portfolio builder projects.

### Line 552
```text
    """Checklist / notes for a range of projects (portfolio builders)."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 553
```text
    start, end = META.get("range", [1, 9])
```
**What it does:** ഈ വരി: Step inside `run_portfolio()`: `start, end = META.get("range", [1, 9])`

### Line 554
```text
    state_path = OUT / "portfolio_state.json"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `state_path = OUT / "portfolio_state.json"`

### Line 555
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 556
```text
    def load():
```
**What it does:** ഈ വരി: Define function `load` — a reusable block of steps.

### Line 557
```text
        if state_path.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if state_path.exists():`

### Line 558
```text
            return json.loads(state_path.read_text(encoding="utf-8"))
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return json.loads(state_path.read_text(encoding="utf-8"))`

### Line 559
```text
        return {"done": {}, "notes": {}}
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return {"done": {}, "notes": {}}`

### Line 560
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 561
```text
    def save(st):
```
**What it does:** ഈ വരി: Define function `save` — a reusable block of steps.

### Line 562
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `save()`: `ensure_out()`

### Line 563
```text
        state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")
```
**What it does:** ഈ വരി: Step inside `save()`: `state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")`

### Line 564
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 565
```text
    st = load()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `st = load()`

### Line 566
```text
    print(TITLE)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(TITLE)`

### Line 567
```text
    print("Checklist for projects", start, "to", end)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Checklist for projects", start, "to", end)`

### Line 568
```text
    print("1) Mark done  2) Show checklist  3) Summary report  4) Quit")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Mark done  2) Show checklist  3) Summary report  4) Quit")`

### Line 569
```text
    c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 570
```text
    if c == "1":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "1":`

### Line 571
```text
        n = ask(f"Project number ({start}-{end}): ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `n = ask(f"Project number ({start}-{end}): ")`

### Line 572
```text
        if n.isdigit() and start <= int(n) <= end:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if n.isdigit() and start <= int(n) <= end:`

### Line 573
```text
            st["done"][n] = True
```
**What it does:** ഈ വരി: Step inside `save()`: `st["done"][n] = True`

### Line 574
```text
            st["notes"][n] = ask("Short note: ")
```
**What it does:** ഈ വരി: Step inside `save()`: `st["notes"][n] = ask("Short note: ")`

### Line 575
```text
            save(st)
```
**What it does:** ഈ വരി: Step inside `save()`: `save(st)`

### Line 576
```text
            print("Saved.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Saved.")`

### Line 577
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 578
```text
            print("Invalid")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Invalid")`

### Line 579
```text
    elif c == "2":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif c == "2":`

### Line 580
```text
        for i in range(start, end + 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i in range(start, end + 1):`

### Line 581
```text
            flag = "[x]" if st["done"].get(str(i)) else "[ ]"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `flag = "[x]" if st["done"].get(str(i)) else "[ ]"`

### Line 582
```text
            note = st["notes"].get(str(i), "")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `note = st["notes"].get(str(i), "")`

### Line 583
```text
            print(f"{flag} Project {i}: {note}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"{flag} Project {i}: {note}")`

### Line 584
```text
    elif c == "3":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 585
```text
        done = sum(1 for i in range(start, end + 1) if st["done"].get(str(i)))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `done = sum(1 for i in range(start, end + 1) if st["done"].get(str(i)))`

### Line 586
```text
        total = end - start + 1
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `total = end - start + 1`

### Line 587
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `save()`: `ensure_out()`

### Line 588
```text
        report = OUT / "summary_report.txt"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `report = OUT / "summary_report.txt"`

### Line 589
```text
        lines = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lines = [`

### Line 590
```text
            f"Portfolio summary - {TITLE}",
```
**What it does:** ഈ വരി: Step inside `save()`: `f"Portfolio summary - {TITLE}",`

### Line 591
```text
            f"Date: {datetime.now().isoformat(timespec='seconds')}",
```
**What it does:** ഈ വരി: Step inside `save()`: `f"Date: {datetime.now().isoformat(timespec='seconds')}",`

### Line 592
```text
            f"Completed: {done}/{total}",
```
**What it does:** ഈ വരി: Step inside `save()`: `f"Completed: {done}/{total}",`

### Line 593
```text
            "",
```
**What it does:** ഈ വരി: Step inside `save()`: `"",`

### Line 594
```text
        ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 595
```text
        for i in range(start, end + 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i in range(start, end + 1):`

### Line 596
```text
            flag = "DONE" if st["done"].get(str(i)) else "TODO"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `flag = "DONE" if st["done"].get(str(i)) else "TODO"`

### Line 597
```text
            note = st["notes"].get(str(i), "")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `note = st["notes"].get(str(i), "")`

### Line 598
```text
            lines.append(f"{flag} Project {i} - {note}")
```
**What it does:** ഈ വരി: Step inside `save()`: `lines.append(f"{flag} Project {i} - {note}")`

### Line 599
```text
        report.write_text("\n".join(lines), encoding="utf-8")
```
**What it does:** ഈ വരി: Step inside `save()`: `report.write_text("\n".join(lines), encoding="utf-8")`

### Line 600
```text
        print("Report:", report)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Report:", report)`

### Line 601
```text
        print("\n".join(lines))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("\n".join(lines))`

### Line 602
```text
    else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 603
```text
        print("Bye!")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Bye!")`

### Line 604
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 605
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 606
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 607
```text
# Special mini-apps (kind-specific flows) — now with live options
```
**What it does:** ഈ വരി: Comment for humans: Special mini-apps (kind-specific flows) — now with live options

### Line 608
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 609
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 610
```text
def special(training) -> bool:
```
**What it does:** ഈ വരി: Run the mini-app that matches this project’s kind from meta.json.

### Line 611
```text
    """Run kind-specific UIs. Return True if this handled the whole run."""
```
**What it does:** ഈ വരി: One-line documentation string for the next code block.

### Line 612
```text
    k = KIND
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `k = KIND`

### Line 613
```text
    if k == "portfolio":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "portfolio":`

### Line 614
```text
        run_portfolio()
```
**What it does:** ഈ വരി: Step inside `special()`: `run_portfolio()`

### Line 615
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 616
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 617
```text
    if k == "game_gesture":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "game_gesture":`

### Line 618
```text
        print("1) Type your move")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type your move")`

### Line 619
```text
        print("2) Camera: show rock/paper/scissors hand (classifies vs samples)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("2) Camera: show rock/paper/scissors hand (classifies vs samples)")`

### Line 620
```text
        print("3) Quit")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("3) Quit")`

### Line 621
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 622
```text
        if c == "3":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "3":`

### Line 623
```text
            print("Bye!")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Bye!")`

### Line 624
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 625
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 626
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 627
```text
                path = capture_from_camera("Show hand sign — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera("Show hand sign — SPACE=snap")`

### Line 628
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 629
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 630
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 631
```text
            lab, conf, nearest = classify(load_image_features(path), training)
```
**What it does:** ഈ വരി: Step inside `special()`: `lab, conf, nearest = classify(load_image_features(path), training)`

### Line 632
```text
            print("Detected gesture:", lab, f"({conf:.0%}) nearest={nearest}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Detected gesture:", lab, f"({conf:.0%}) nearest={nearest}")`

### Line 633
```text
            move = lab if lab in LABELS else ask("Could not match. Type rock/paper/scissors: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `move = lab if lab in LABELS else ask("Could not match. Type rock/paper/scissors: ").lower()`

### Line 634
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 635
```text
            move = ask("Your move rock/paper/scissors: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `move = ask("Your move rock/paper/scissors: ").lower()`

### Line 636
```text
        move = {"r": "rock", "p": "paper", "s": "scissors"}.get(move, move)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `move = {"r": "rock", "p": "paper", "s": "scissors"}.get(move, move)`

### Line 637
```text
        if move not in LABELS:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if move not in LABELS:`

### Line 638
```text
            print("Unknown")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Unknown")`

### Line 639
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 640
```text
        ai = random.choice(LABELS)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `ai = random.choice(LABELS)`

### Line 641
```text
        print("AI plays:", ai)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("AI plays:", ai)`

### Line 642
```text
        if move == ai:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if move == ai:`

### Line 643
```text
            print("TIE")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("TIE")`

### Line 644
```text
        elif (move, ai) in {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")}:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif (move, ai) in {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock`

### Line 645
```text
            print("YOU WIN")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("YOU WIN")`

### Line 646
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 647
```text
            print("AI WINS")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("AI WINS")`

### Line 648
```text
        print("Kid meaning: classify gesture, then apply game rules.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: classify gesture, then apply game rules.")`

### Line 649
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 650
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 651
```text
    if k == "command_sim":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "command_sim":`

### Line 652
```text
        print("1) Type commands")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type commands")`

### Line 653
```text
        print("2) Speak commands (speech-to-text or type fallback)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("2) Speak commands (speech-to-text or type fallback)")`

### Line 654
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 655
```text
        x = y = 2
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `x = y = 2`

### Line 656
```text
        dir_i = 0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `dir_i = 0`

### Line 657
```text
        dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `dirs = [(0, -1), (1, 0), (0, 1), (-1, 0)]`

### Line 658
```text
        names = list("NESW")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `names = list("NESW")`

### Line 659
```text
        for step in range(5):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for step in range(5):`

### Line 660
```text
            if mode == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if mode == "2":`

### Line 661
```text
                cmd = speech_to_text(3.0).lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `cmd = speech_to_text(3.0).lower()`

### Line 662
```text
            else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 663
```text
                cmd = ask(f"Step {step+1} command forward/stop/left/right: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `cmd = ask(f"Step {step+1} command forward/stop/left/right: ").lower()`

### Line 664
```text
            if "left" in cmd:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "left" in cmd:`

### Line 665
```text
                dir_i = (dir_i - 1) % 4
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `dir_i = (dir_i - 1) % 4`

### Line 666
```text
                action = "left"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `action = "left"`

### Line 667
```text
            elif "right" in cmd:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif "right" in cmd:`

### Line 668
```text
                dir_i = (dir_i + 1) % 4
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `dir_i = (dir_i + 1) % 4`

### Line 669
```text
                action = "right"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `action = "right"`

### Line 670
```text
            elif "forward" in cmd or "go" in cmd:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif "forward" in cmd or "go" in cmd:`

### Line 671
```text
                dx, dy = dirs[dir_i]
```
**What it does:** ഈ വരി: Step inside `special()`: `dx, dy = dirs[dir_i]`

### Line 672
```text
                x = max(0, min(4, x + dx))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `x = max(0, min(4, x + dx))`

### Line 673
```text
                y = max(0, min(4, y + dy))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `y = max(0, min(4, y + dy))`

### Line 674
```text
                action = "forward"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `action = "forward"`

### Line 675
```text
            else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 676
```text
                action = "stop"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `action = "stop"`

### Line 677
```text
            print(
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(`

### Line 678
```text
                f"Car at ({x},{y}) facing {names[dir_i]} | {DEMO_MAP.get(action, action)}"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"Car at ({x},{y}) facing {names[dir_i]} | {DEMO_MAP.get(action, action)}"`

### Line 679
```text
            )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 680
```text
        print("Kid meaning: commands become robot actions.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: commands become robot actions.")`

### Line 681
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 682
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 683
```text
    if k == "chatbot":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "chatbot":`

### Line 684
```text
        faq = {
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `faq = {`

### Line 685
```text
            "timing": "School runs 9:00 AM to 3:30 PM on weekdays.",
```
**What it does:** ഈ വരി: Step inside `special()`: `"timing": "School runs 9:00 AM to 3:30 PM on weekdays.",`

### Line 686
```text
            "exam": "Exams are announced two weeks early on the notice board.",
```
**What it does:** ഈ വരി: Step inside `special()`: `"exam": "Exams are announced two weeks early on the notice board.",`

### Line 687
```text
            "holiday": "Next holiday list is with the class teacher.",
```
**What it does:** ഈ വരി: Step inside `special()`: `"holiday": "Next holiday list is with the class teacher.",`

### Line 688
```text
            "contact": "Office phone: 000-123-4567 (demo number).",
```
**What it does:** ഈ വരി: Step inside `special()`: `"contact": "Office phone: 000-123-4567 (demo number).",`

### Line 689
```text
        }
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 690
```text
        print("1) Type question  2) Speak question")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type question  2) Speak question")`

### Line 691
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 692
```text
        q = speech_to_text(4.0).lower() if mode == "2" else ask(
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `q = speech_to_text(4.0).lower() if mode == "2" else ask(`

### Line 693
```text
            "Ask about timing/exam/holiday/contact: "
```
**What it does:** ഈ വരി: Step inside `special()`: `"Ask about timing/exam/holiday/contact: "`

### Line 694
```text
        ).lower()
```
**What it does:** ഈ വരി: Step inside `special()`: `).lower()`

### Line 695
```text
        lab = "timing"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "timing"`

### Line 696
```text
        if any(w in q for w in ["exam", "test"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in q for w in ["exam", "test"]):`

### Line 697
```text
            lab = "exam"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "exam"`

### Line 698
```text
        if any(w in q for w in ["holiday", "leave"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in q for w in ["holiday", "leave"]):`

### Line 699
```text
            lab = "holiday"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "holiday"`

### Line 700
```text
        if any(w in q for w in ["contact", "phone", "call"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in q for w in ["contact", "phone", "call"]):`

### Line 701
```text
            lab = "contact"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "contact"`

### Line 702
```text
        print("Intent:", lab)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Intent:", lab)`

### Line 703
```text
        print("Answer:", faq[lab])
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Answer:", faq[lab])`

### Line 704
```text
        print("Kid meaning: match intent then reply.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: match intent then reply.")`

### Line 705
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 706
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 707
```text
    if k == "translate":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "translate":`

### Line 708
```text
        table = {
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `table = {`

### Line 709
```text
            "hello": ("hello", "നമസ്കാരം"),
```
**What it does:** ഈ വരി: Step inside `special()`: `"hello": ("hello", "നമസ്കാരം"),`

### Line 710
```text
            "thank you": ("thank you", "നന്ദി"),
```
**What it does:** ഈ വരി: Step inside `special()`: `"thank you": ("thank you", "നന്ദി"),`

### Line 711
```text
            "school": ("school", "സ്കൂൾ"),
```
**What it does:** ഈ വരി: Step inside `special()`: `"school": ("school", "സ്കൂൾ"),`

### Line 712
```text
            "friend": ("friend", "സുഹൃത്ത്"),
```
**What it does:** ഈ വരി: Step inside `special()`: `"friend": ("friend", "സുഹൃത്ത്"),`

### Line 713
```text
            "water": ("water", "വെള്ളം"),
```
**What it does:** ഈ വരി: Step inside `special()`: `"water": ("water", "വെള്ളം"),`

### Line 714
```text
        }
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 715
```text
        print("1) Type phrase  2) Speak phrase")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type phrase  2) Speak phrase")`

### Line 716
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 717
```text
        text = speech_to_text(3.0).lower() if mode == "2" else ask(
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = speech_to_text(3.0).lower() if mode == "2" else ask(`

### Line 718
```text
            "Type hello/thank you/school/friend/water: "
```
**What it does:** ഈ വരി: Step inside `special()`: `"Type hello/thank you/school/friend/water: "`

### Line 719
```text
        ).lower()
```
**What it does:** ഈ വരി: Step inside `special()`: `).lower()`

### Line 720
```text
        key = text if text in table else next((kk for kk in table if kk in text), "")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `key = text if text in table else next((kk for kk in table if kk in text), "")`

### Line 721
```text
        if key:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if key:`

### Line 722
```text
            print("English:", table[key][0])
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("English:", table[key][0])`

### Line 723
```text
            print("Malayalam:", table[key][1])
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Malayalam:", table[key][1])`

### Line 724
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 725
```text
            print("Unknown phrase in demo dictionary")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Unknown phrase in demo dictionary")`

### Line 726
```text
        print("Kid meaning: translation maps language patterns.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: translation maps language patterns.")`

### Line 727
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 728
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 729
```text
    if k == "qa":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "qa":`

### Line 730
```text
        kb = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `kb = (`

### Line 731
```text
            "Kerala is a state in India known for backwaters and schools. "
```
**What it does:** ഈ വരി: Step inside `special()`: `"Kerala is a state in India known for backwaters and schools. "`

### Line 732
```text
            "Artificial intelligence helps computers learn patterns from data. "
```
**What it does:** ഈ വരി: Step inside `special()`: `"Artificial intelligence helps computers learn patterns from data. "`

### Line 733
```text
            "A model uses features, not human feelings, to make predictions."
```
**What it does:** ഈ വരി: Step inside `special()`: `"A model uses features, not human feelings, to make predictions."`

### Line 734
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 735
```text
        print(kb)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(kb)`

### Line 736
```text
        print("1) Type question  2) Speak question")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type question  2) Speak question")`

### Line 737
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 738
```text
        q = speech_to_text(4.0).lower() if mode == "2" else ask("Your question: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `q = speech_to_text(4.0).lower() if mode == "2" else ask("Your question: ").lower()`

### Line 739
```text
        sents = [s.strip() for s in kb.split(".") if s.strip()]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `sents = [s.strip() for s in kb.split(".") if s.strip()]`

### Line 740
```text
        best = max(
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `best = max(`

### Line 741
```text
            sents, key=lambda s: sum(1 for w in q.split() if w and w in s.lower())
```
**What it does:** ഈ വരി: Step inside `special()`: `sents, key=lambda s: sum(1 for w in q.split() if w and w in s.lower())`

### Line 742
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 743
```text
        print("Answer:", best)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Answer:", best)`

### Line 744
```text
        print("Kid meaning: retrieve best matching sentence.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: retrieve best matching sentence.")`

### Line 745
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 746
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 747
```text
    if k == "recommend":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "recommend":`

### Line 748
```text
        movies = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `movies = [`

### Line 749
```text
            ("Space Penguins", {"space", "fun", "kids"}),
```
**What it does:** ഈ വരി: Step inside `special()`: `("Space Penguins", {"space", "fun", "kids"}),`

### Line 750
```text
            ("Jungle Robot", {"robot", "adventure", "kids"}),
```
**What it does:** ഈ വരി: Step inside `special()`: `("Jungle Robot", {"robot", "adventure", "kids"}),`

### Line 751
```text
            ("Mystery Train", {"mystery", "adventure"}),
```
**What it does:** ഈ വരി: Step inside `special()`: `("Mystery Train", {"mystery", "adventure"}),`

### Line 752
```text
            ("Ocean Songs", {"music", "ocean", "calm"}),
```
**What it does:** ഈ വരി: Step inside `special()`: `("Ocean Songs", {"music", "ocean", "calm"}),`

### Line 753
```text
            ("Code Heroes", {"robot", "school", "fun"}),
```
**What it does:** ഈ വരി: Step inside `special()`: `("Code Heroes", {"robot", "school", "fun"}),`

### Line 754
```text
        ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 755
```text
        print("Choices:", ", ".join(m for m, _ in movies))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Choices:", ", ".join(m for m, _ in movies))`

### Line 756
```text
        liked = [ask("Like 1: "), ask("Like 2: "), ask("Like 3: ")]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `liked = [ask("Like 1: "), ask("Like 2: "), ask("Like 3: ")]`

### Line 757
```text
        tags = set()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `tags = set()`

### Line 758
```text
        for name, t in movies:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for name, t in movies:`

### Line 759
```text
            if any(
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(`

### Line 760
```text
                L and (L.lower() in name.lower() or name.lower() in L.lower())
```
**What it does:** ഈ വരി: Step inside `special()`: `L and (L.lower() in name.lower() or name.lower() in L.lower())`

### Line 761
```text
                for L in liked
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for L in liked`

### Line 762
```text
            ):
```
**What it does:** ഈ വരി: Step inside `special()`: `):`

### Line 763
```text
                tags |= t
```
**What it does:** ഈ വരി: Step inside `special()`: `tags |= t`

### Line 764
```text
        if not tags:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not tags:`

### Line 765
```text
            tags = {"fun", "kids"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `tags = {"fun", "kids"}`

### Line 766
```text
        scored = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `scored = []`

### Line 767
```text
        for name, t in movies:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for name, t in movies:`

### Line 768
```text
            if any(L and L.lower() in name.lower() for L in liked if L):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(L and L.lower() in name.lower() for L in liked if L):`

### Line 769
```text
                continue
```
**What it does:** ഈ വരി: Skip the rest of this loop body and go to the next item.

### Line 770
```text
            scored.append((len(tags & t), name))
```
**What it does:** ഈ വരി: Step inside `special()`: `scored.append((len(tags & t), name))`

### Line 771
```text
        scored.sort(reverse=True)
```
**What it does:** ഈ വരി: Step inside `special()`: `scored.sort(reverse=True)`

### Line 772
```text
        print("Recommendations:")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Recommendations:")`

### Line 773
```text
        for sc, name in scored[:3]:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for sc, name in scored[:3]:`

### Line 774
```text
            print(f"- {name} (score {sc})")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"- {name} (score {sc})")`

### Line 775
```text
        print("Kid meaning: similar tags create recommendations.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: similar tags create recommendations.")`

### Line 776
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 777
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 778
```text
    if k == "summarize":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "summarize":`

### Line 779
```text
        print("1) Type / paste text  2) Speak a short paragraph")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type / paste text  2) Speak a short paragraph")`

### Line 780
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 781
```text
        text = speech_to_text(8.0) if mode == "2" else ask("Paste one news paragraph: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = speech_to_text(8.0) if mode == "2" else ask("Paste one news paragraph: ")`

### Line 782
```text
        sents = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `sents = [`

### Line 783
```text
            s.strip()
```
**What it does:** ഈ വരി: Step inside `special()`: `s.strip()`

### Line 784
```text
            for s in text.replace("!", ".").replace("?", ".").split(".")
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for s in text.replace("!", ".").replace("?", ".").split(".")`

### Line 785
```text
            if s.strip()
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if s.strip()`

### Line 786
```text
        ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 787
```text
        if not sents:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not sents:`

### Line 788
```text
            print("No text")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("No text")`

### Line 789
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 790
```text
        freq = {}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `freq = {}`

### Line 791
```text
        for w in text.lower().split():
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for w in text.lower().split():`

### Line 792
```text
            if len(w) > 3:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if len(w) > 3:`

### Line 793
```text
                freq[w] = freq.get(w, 0) + 1
```
**What it does:** ഈ വരി: Step inside `special()`: `freq[w] = freq.get(w, 0) + 1`

### Line 794
```text
        ranked = sorted(
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `ranked = sorted(`

### Line 795
```text
            sents,
```
**What it does:** ഈ വരി: Step inside `special()`: `sents,`

### Line 796
```text
            key=lambda s: sum(freq.get(w, 0) for w in s.lower().split()),
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `key=lambda s: sum(freq.get(w, 0) for w in s.lower().split()),`

### Line 797
```text
            reverse=True,
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `reverse=True,`

### Line 798
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 799
```text
        print("Summary:")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Summary:")`

### Line 800
```text
        for i, s in enumerate(ranked[:3], 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i, s in enumerate(ranked[:3], 1):`

### Line 801
```text
            print(f"{i}. {s}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"{i}. {s}")`

### Line 802
```text
        print("Kid meaning: frequent words help pick key sentences.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: frequent words help pick key sentences.")`

### Line 803
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 804
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 805
```text
    if k == "writing":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "writing":`

### Line 806
```text
        print("1) Type sentence  2) Speak sentence")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type sentence  2) Speak sentence")`

### Line 807
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 808
```text
        text = speech_to_text(5.0) if mode == "2" else ask("Type a sentence: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = speech_to_text(5.0) if mode == "2" else ask("Type a sentence: ")`

### Line 809
```text
        fixes = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `fixes = []`

### Line 810
```text
        if text and text[0].islower():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if text and text[0].islower():`

### Line 811
```text
            fixes.append("Start with a capital letter.")
```
**What it does:** ഈ വരി: Step inside `special()`: `fixes.append("Start with a capital letter.")`

### Line 812
```text
        if text and text[-1] not in ".?!":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if text and text[-1] not in ".?!":`

### Line 813
```text
            fixes.append("Add ending punctuation.")
```
**What it does:** ഈ വരി: Step inside `special()`: `fixes.append("Add ending punctuation.")`

### Line 814
```text
        for bad, good in {"teh": "the", "recieve": "receive", "seperate": "separate"}.items():
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for bad, good in {"teh": "the", "recieve": "receive", "seperate": "separate"}.items():`

### Line 815
```text
            if bad in text.lower():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if bad in text.lower():`

### Line 816
```text
                fixes.append(f"Spelling: {bad} -> {good}")
```
**What it does:** ഈ വരി: Step inside `special()`: `fixes.append(f"Spelling: {bad} -> {good}")`

### Line 817
```text
        if fixes:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if fixes:`

### Line 818
```text
            print("Needs fixes:")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Needs fixes:")`

### Line 819
```text
            for f in fixes:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for f in fixes:`

### Line 820
```text
                print("-", f)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("-", f)`

### Line 821
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 822
```text
            print("Looks good!")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Looks good!")`

### Line 823
```text
        print("Kid meaning: language tools check patterns.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: language tools check patterns.")`

### Line 824
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 825
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 826
```text
    if k == "assistant":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "assistant":`

### Line 827
```text
        print("Wake word demo: start with hey buddy")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Wake word demo: start with hey buddy")`

### Line 828
```text
        print("1) Type  2) Speak")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type  2) Speak")`

### Line 829
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 830
```text
        line = speech_to_text(4.0).lower() if mode == "2" else ask("> ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `line = speech_to_text(4.0).lower() if mode == "2" else ask("> ").lower()`

### Line 831
```text
        if not line.startswith("hey buddy"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not line.startswith("hey buddy"):`

### Line 832
```text
            # Allow spoken form without exact wake if they said buddy/time/joke
```
**What it does:** ഈ വരി: Comment for humans: Allow spoken form without exact wake if they said buddy/time/joke

### Line 833
```text
            if "buddy" in line or line.startswith("hey"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "buddy" in line or line.startswith("hey"):`

### Line 834
```text
                pass
```
**What it does:** ഈ വരി: Do nothing placeholder (keeps syntax valid).

### Line 835
```text
            else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 836
```text
                print("Say: hey buddy ...")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Say: hey buddy ...")`

### Line 837
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 838
```text
        cmd = line.replace("hey buddy", "", 1).strip()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `cmd = line.replace("hey buddy", "", 1).strip()`

### Line 839
```text
        if "time" in cmd:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "time" in cmd:`

### Line 840
```text
            print("Time:", datetime.now().strftime("%H:%M"))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Time:", datetime.now().strftime("%H:%M"))`

### Line 841
```text
        elif "joke" in cmd:
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif "joke" in cmd:`

### Line 842
```text
            print("Why did the robot go to school? To improve its data-tude!")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Why did the robot go to school? To improve its data-tude!")`

### Line 843
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 844
```text
            print("Try: hey buddy time / hey buddy joke")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Try: hey buddy time / hey buddy joke")`

### Line 845
```text
        print("Kid meaning: wake word opens command listening.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: wake word opens command listening.")`

### Line 846
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 847
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 848
```text
    if k == "notepad":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "notepad":`

### Line 849
```text
        print("1) Type spoken-like words  2) Live speech-to-text")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type spoken-like words  2) Live speech-to-text")`

### Line 850
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 851
```text
        if mode == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if mode == "2":`

### Line 852
```text
            raw = speech_to_text(6.0)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `raw = speech_to_text(6.0)`

### Line 853
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 854
```text
            raw = ask("Type spoken-like words (use period/comma): ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `raw = ask("Type spoken-like words (use period/comma): ")`

### Line 855
```text
        text = raw.replace(" period", ".").replace(" comma", ",")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = raw.replace(" period", ".").replace(" comma", ",")`

### Line 856
```text
        if text:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if text:`

### Line 857
```text
            text = text[0].upper() + text[1:]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = text[0].upper() + text[1:]`

### Line 858
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 859
```text
        path = OUT / "notes.txt"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = OUT / "notes.txt"`

### Line 860
```text
        with path.open("a", encoding="utf-8") as f:
```
**What it does:** ഈ വരി: Open a resource (file/mic) safely and close it automatically. `with path.open("a", encoding="utf-8") as f:`

### Line 861
```text
            f.write(text + "\n")
```
**What it does:** ഈ വരി: Step inside `special()`: `f.write(text + "\n")`

### Line 862
```text
        print("Saved", path)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Saved", path)`

### Line 863
```text
        print(text)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(text)`

### Line 864
```text
        print("Kid meaning: speech-like words become notes.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: speech-like words become notes.")`

### Line 865
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 866
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 867
```text
    if k == "dashboard":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "dashboard":`

### Line 868
```text
        samples = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `samples = [`

### Line 869
```text
            "I love this product",
```
**What it does:** ഈ വരി: Step inside `special()`: `"I love this product",`

### Line 870
```text
            "worst quality ever",
```
**What it does:** ഈ വരി: Step inside `special()`: `"worst quality ever",`

### Line 871
```text
            "amazing and great",
```
**What it does:** ഈ വരി: Step inside `special()`: `"amazing and great",`

### Line 872
```text
            "bad and broken",
```
**What it does:** ഈ വരി: Step inside `special()`: `"bad and broken",`

### Line 873
```text
            "happy with the item",
```
**What it does:** ഈ വരി: Step inside `special()`: `"happy with the item",`

### Line 874
```text
            "terrible service",
```
**What it does:** ഈ വരി: Step inside `special()`: `"terrible service",`

### Line 875
```text
        ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 876
```text
        train = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `train = [`

### Line 877
```text
            ("positive", text_features("love great amazing happy good"), Path("p")),
```
**What it does:** ഈ വരി: Step inside `special()`: `("positive", text_features("love great amazing happy good"), Path("p")),`

### Line 878
```text
            ("negative", text_features("bad worst terrible broken hate"), Path("n")),
```
**What it does:** ഈ വരി: Step inside `special()`: `("negative", text_features("bad worst terrible broken hate"), Path("n")),`

### Line 879
```text
        ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 880
```text
        pos = neg = 0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `pos = neg = 0`

### Line 881
```text
        for s in samples:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for s in samples:`

### Line 882
```text
            lab, _, _ = classify(text_features(s), train)
```
**What it does:** ഈ വരി: Step inside `special()`: `lab, _, _ = classify(text_features(s), train)`

### Line 883
```text
            if lab == "positive":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if lab == "positive":`

### Line 884
```text
                pos += 1
```
**What it does:** ഈ വരി: Step inside `special()`: `pos += 1`

### Line 885
```text
            else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 886
```text
                neg += 1
```
**What it does:** ഈ വരി: Step inside `special()`: `neg += 1`

### Line 887
```text
        print("positive |", "#" * pos, pos)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("positive |", "#" * pos, pos)`

### Line 888
```text
        print("negative |", "#" * neg, neg)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("negative |", "#" * neg, neg)`

### Line 889
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 890
```text
        (OUT / "dashboard.txt").write_text(
```
**What it does:** ഈ വരി: Step inside `special()`: `(OUT / "dashboard.txt").write_text(`

### Line 891
```text
            f"positive={pos}\nnegative={neg}\n", encoding="utf-8"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"positive={pos}\nnegative={neg}\n", encoding="utf-8"`

### Line 892
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 893
```text
        print("Kid meaning: classify text, then chart counts.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: classify text, then chart counts.")`

### Line 894
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 895
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 896
```text
    if k == "gen_image":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "gen_image":`

### Line 897
```text
        if Image is None:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if Image is None:`

### Line 898
```text
            print("Pillow missing — pip install Pillow")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Pillow missing — pip install Pillow")`

### Line 899
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 900
```text
        prompt = ask("Describe scene (robot tree moon car sun): ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `prompt = ask("Describe scene (robot tree moon car sun): ").lower()`

### Line 901
```text
        img = Image.new("RGB", (256, 256), (20, 20, 40))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `img = Image.new("RGB", (256, 256), (20, 20, 40))`

### Line 902
```text
        d = ImageDraw.Draw(img)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `d = ImageDraw.Draw(img)`

### Line 903
```text
        if "sun" in prompt or "day" in prompt:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "sun" in prompt or "day" in prompt:`

### Line 904
```text
            img.paste((135, 206, 235), [0, 0, 256, 256])
```
**What it does:** ഈ വരി: Step inside `special()`: `img.paste((135, 206, 235), [0, 0, 256, 256])`

### Line 905
```text
            d = ImageDraw.Draw(img)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `d = ImageDraw.Draw(img)`

### Line 906
```text
            d.ellipse((180, 20, 230, 70), fill=(255, 220, 50))
```
**What it does:** ഈ വരി: Step inside `special()`: `d.ellipse((180, 20, 230, 70), fill=(255, 220, 50))`

### Line 907
```text
        if "moon" in prompt or "night" in prompt:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "moon" in prompt or "night" in prompt:`

### Line 908
```text
            d.ellipse((180, 20, 230, 70), fill=(230, 230, 250))
```
**What it does:** ഈ വരി: Step inside `special()`: `d.ellipse((180, 20, 230, 70), fill=(230, 230, 250))`

### Line 909
```text
        if "tree" in prompt:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "tree" in prompt:`

### Line 910
```text
            d.rectangle((50, 140, 70, 220), fill=(120, 70, 20))
```
**What it does:** ഈ വരി: Step inside `special()`: `d.rectangle((50, 140, 70, 220), fill=(120, 70, 20))`

### Line 911
```text
            d.ellipse((30, 90, 90, 160), fill=(30, 150, 50))
```
**What it does:** ഈ വരി: Step inside `special()`: `d.ellipse((30, 90, 90, 160), fill=(30, 150, 50))`

### Line 912
```text
        if "robot" in prompt:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "robot" in prompt:`

### Line 913
```text
            d.rectangle((140, 120, 200, 200), fill=(160, 160, 180))
```
**What it does:** ഈ വരി: Step inside `special()`: `d.rectangle((140, 120, 200, 200), fill=(160, 160, 180))`

### Line 914
```text
        if "car" in prompt:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if "car" in prompt:`

### Line 915
```text
            d.rectangle((40, 180, 130, 210), fill=(200, 40, 40))
```
**What it does:** ഈ വരി: Step inside `special()`: `d.rectangle((40, 180, 130, 210), fill=(200, 40, 40))`

### Line 916
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 917
```text
        path = OUT / "generated.png"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = OUT / "generated.png"`

### Line 918
```text
        img.save(path)
```
**What it does:** ഈ വരി: Step inside `special()`: `img.save(path)`

### Line 919
```text
        print("Generated:", path)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Generated:", path)`

### Line 920
```text
        print("Kid meaning: a prompt guides generated shapes.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: a prompt guides generated shapes.")`

### Line 921
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 922
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 923
```text
    if k == "prompt_arena":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "prompt_arena":`

### Line 924
```text
        print("1) Type prompt  2) Speak prompt")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type prompt  2) Speak prompt")`

### Line 925
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 926
```text
        prompt = speech_to_text(6.0) if mode == "2" else ask("Enter a prompt: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `prompt = speech_to_text(6.0) if mode == "2" else ask("Enter a prompt: ")`

### Line 927
```text
        score = 0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `score = 0`

### Line 928
```text
        tips = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `tips = []`

### Line 929
```text
        if len(prompt.split()) >= 8:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if len(prompt.split()) >= 8:`

### Line 930
```text
            score += 1
```
**What it does:** ഈ വരി: Step inside `special()`: `score += 1`

### Line 931
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 932
```text
            tips.append("Add more detail.")
```
**What it does:** ഈ വരി: Step inside `special()`: `tips.append("Add more detail.")`

### Line 933
```text
        if any(w in prompt.lower() for w in ["you are", "act as", "role"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in prompt.lower() for w in ["you are", "act as", "role"]):`

### Line 934
```text
            score += 1
```
**What it does:** ഈ വരി: Step inside `special()`: `score += 1`

### Line 935
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 936
```text
            tips.append("Add a role.")
```
**What it does:** ഈ വരി: Step inside `special()`: `tips.append("Add a role.")`

### Line 937
```text
        if any(w in prompt.lower() for w in ["don't", "do not", "avoid", "without"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in prompt.lower() for w in ["don't", "do not", "avoid", "without"]):`

### Line 938
```text
            score += 1
```
**What it does:** ഈ വരി: Step inside `special()`: `score += 1`

### Line 939
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 940
```text
            tips.append("Add what to avoid.")
```
**What it does:** ഈ വരി: Step inside `special()`: `tips.append("Add what to avoid.")`

### Line 941
```text
        if any(w in prompt.lower() for w in ["steps", "list", "format", "json", "bullet"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in prompt.lower() for w in ["steps", "list", "format", "json", "bullet"]):`

### Line 942
```text
            score += 1
```
**What it does:** ഈ വരി: Step inside `special()`: `score += 1`

### Line 943
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 944
```text
            tips.append("Ask for output format.")
```
**What it does:** ഈ വരി: Step inside `special()`: `tips.append("Ask for output format.")`

### Line 945
```text
        print("Score:", score, "/ 4 =>", "strong" if score >= 3 else "weak")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Score:", score, "/ 4 =>", "strong" if score >= 3 else "weak")`

### Line 946
```text
        for t in tips:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for t in tips:`

### Line 947
```text
            print("-", t)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("-", t)`

### Line 948
```text
        print("Kid meaning: better prompts give better AI results.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: better prompts give better AI results.")`

### Line 949
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 950
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 951
```text
    if k == "comic":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "comic":`

### Line 952
```text
        idea = ask("Story idea: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `idea = ask("Story idea: ")`

### Line 953
```text
        hero = ask("Hero name: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `hero = ask("Hero name: ")`

### Line 954
```text
        print("Panel 1:", f"{hero} finds a problem about {idea}.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Panel 1:", f"{hero} finds a problem about {idea}.")`

### Line 955
```text
        print("Panel 2:", f"{hero} tries an AI idea.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Panel 2:", f"{hero} tries an AI idea.")`

### Line 956
```text
        print("Panel 3:", f"{hero} helps everyone.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Panel 3:", f"{hero} helps everyone.")`

### Line 957
```text
        print("Kid meaning: one idea expands into panels.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: one idea expands into panels.")`

### Line 958
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 959
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 960
```text
    if k == "story":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "story":`

### Line 961
```text
        print("You wake in a school lab. A robot waves.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("You wake in a school lab. A robot waves.")`

### Line 962
```text
        c1 = ask("(a) talk to robot (b) open box: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c1 = ask("(a) talk to robot (b) open box: ").lower()`

### Line 963
```text
        if c1.startswith("a"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c1.startswith("a"):`

### Line 964
```text
            c2 = ask("(a) water helper (b) homework helper: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c2 = ask("(a) water helper (b) homework helper: ").lower()`

### Line 965
```text
            end = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `end = (`

### Line 966
```text
                "build a clean-water alert"
```
**What it does:** ഈ വരി: Step inside `special()`: `"build a clean-water alert"`

### Line 967
```text
                if c2.startswith("a")
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c2.startswith("a")`

### Line 968
```text
                else "build a study coach"
```
**What it does:** ഈ വരി: Step inside `special()`: `else "build a study coach"`

### Line 969
```text
            )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 970
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 971
```text
            c2 = ask("(a) follow map (b) call friends: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c2 = ask("(a) follow map (b) call friends: ").lower()`

### Line 972
```text
            end = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `end = (`

### Line 973
```text
                "find a secret eco garden"
```
**What it does:** ഈ വരി: Step inside `special()`: `"find a secret eco garden"`

### Line 974
```text
                if c2.startswith("a")
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c2.startswith("a")`

### Line 975
```text
                else "solve it as a team"
```
**What it does:** ഈ വരി: Step inside `special()`: `else "solve it as a team"`

### Line 976
```text
            )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 977
```text
        print("Ending: you", end)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Ending: you", end)`

### Line 978
```text
        print("Kid meaning: branch choices change story paths.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: branch choices change story paths.")`

### Line 979
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 980
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 981
```text
    if k == "logo":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "logo":`

### Line 982
```text
        brand = ask("Brand name: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `brand = ask("Brand name: ")`

### Line 983
```text
        vibe = ask("Vibe eco/fast/fun/smart: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `vibe = ask("Vibe eco/fast/fun/smart: ").lower()`

### Line 984
```text
        styles = {
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `styles = {`

### Line 985
```text
            "eco": [f"[~{brand}~]", f"({brand})"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"eco": [f"[~{brand}~]", f"({brand})"],`

### Line 986
```text
            "fast": [f">>{brand}", f"{brand}>>"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"fast": [f">>{brand}", f"{brand}>>"],`

### Line 987
```text
            "fun": [f"*{brand}*", f"^{brand}^"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"fun": [f"*{brand}*", f"^{brand}^"],`

### Line 988
```text
            "smart": [f"[#{brand}]", f"AI:{brand}"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"smart": [f"[#{brand}]", f"AI:{brand}"],`

### Line 989
```text
        }
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 990
```text
        for i, o in enumerate(styles.get(vibe, styles["smart"]), 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i, o in enumerate(styles.get(vibe, styles["smart"]), 1):`

### Line 991
```text
            print(i, o)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(i, o)`

### Line 992
```text
        print("Kid meaning: style words create design variations.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: style words create design variations.")`

### Line 993
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 994
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 995
```text
    if k == "persona_chat":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "persona_chat":`

### Line 996
```text
        who = ask("Persona gandhi/lincoln/tesla: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `who = ask("Persona gandhi/lincoln/tesla: ").lower()`

### Line 997
```text
        if who not in LABELS:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if who not in LABELS:`

### Line 998
```text
            who = LABELS[0] if LABELS else "gandhi"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `who = LABELS[0] if LABELS else "gandhi"`

### Line 999
```text
        print("1) Type question  2) Speak question")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type question  2) Speak question")`

### Line 1000
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1001
```text
        q = speech_to_text(5.0) if mode == "2" else ask("Your question: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `q = speech_to_text(5.0) if mode == "2" else ask("Your question: ")`

### Line 1002
```text
        style = {
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style = {`

### Line 1003
```text
            "gandhi": "with peace and simple living",
```
**What it does:** ഈ വരി: Step inside `special()`: `"gandhi": "with peace and simple living",`

### Line 1004
```text
            "lincoln": "with honesty and careful words",
```
**What it does:** ഈ വരി: Step inside `special()`: `"lincoln": "with honesty and careful words",`

### Line 1005
```text
            "tesla": "with invention and electricity curiosity",
```
**What it does:** ഈ വരി: Step inside `special()`: `"tesla": "with invention and electricity curiosity",`

### Line 1006
```text
        }.get(who, "with kindness")
```
**What it does:** ഈ വരി: Step inside `special()`: `}.get(who, "with kindness")`

### Line 1007
```text
        print(
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(`

### Line 1008
```text
            f"{who.title()}: Let us think {style} about '{q}'. Learning and service matter most."
```
**What it does:** ഈ വരി: Step inside `special()`: `f"{who.title()}: Let us think {style} about '{q}'. Learning and service matter most."`

### Line 1009
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1010
```text
        print("Kid meaning: persona prompts change reply style.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: persona prompts change reply style.")`

### Line 1011
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1012
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1013
```text
    if k == "music_gen":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "music_gen":`

### Line 1014
```text
        mood = ask("Mood happy/calm/thrilling: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mood = ask("Mood happy/calm/thrilling: ").lower()`

### Line 1015
```text
        if mood not in LABELS:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if mood not in LABELS:`

### Line 1016
```text
            mood = LABELS[0] if LABELS else "happy"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mood = LABELS[0] if LABELS else "happy"`

### Line 1017
```text
        scale = {
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `scale = {`

### Line 1018
```text
            "happy": ["C", "D", "E", "G", "A"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"happy": ["C", "D", "E", "G", "A"],`

### Line 1019
```text
            "calm": ["C", "E", "F", "A"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"calm": ["C", "E", "F", "A"],`

### Line 1020
```text
            "thrilling": ["D", "F", "G", "B"],
```
**What it does:** ഈ വരി: Step inside `special()`: `"thrilling": ["D", "F", "G", "B"],`

### Line 1021
```text
        }.get(mood, ["C", "E", "G"])
```
**What it does:** ഈ വരി: Step inside `special()`: `}.get(mood, ["C", "E", "G"])`

### Line 1022
```text
        notes = [random.choice(scale) for _ in range(8)]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `notes = [random.choice(scale) for _ in range(8)]`

### Line 1023
```text
        print("Melody:", " - ".join(notes))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Melody:", " - ".join(notes))`

### Line 1024
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 1025
```text
        (OUT / "melody.txt").write_text(" ".join(notes), encoding="utf-8")
```
**What it does:** ഈ വരി: Step inside `special()`: `(OUT / "melody.txt").write_text(" ".join(notes), encoding="utf-8")`

### Line 1026
```text
        print("Kid meaning: mood rules choose note patterns.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: mood rules choose note patterns.")`

### Line 1027
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1028
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1029
```text
    if k == "codegen":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "codegen":`

### Line 1030
```text
        idea = ask("Tiny game idea: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `idea = ask("Tiny game idea: ")`

### Line 1031
```text
        code = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `code = (`

### Line 1032
```text
            f"# Starter for: {idea}\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"# Starter for: {idea}\n"`

### Line 1033
```text
            "print('Welcome')\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"print('Welcome')\n"`

### Line 1034
```text
            "score = 0\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"score = 0\n"`

### Line 1035
```text
            "if input('Type go: ').lower() == 'go':\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"if input('Type go: ').lower() == 'go':\n"`

### Line 1036
```text
            "    score += 1\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"    score += 1\n"`

### Line 1037
```text
            "print('Score', score)\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"print('Score', score)\n"`

### Line 1038
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1039
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 1040
```text
        path = OUT / "starter_game.py"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = OUT / "starter_game.py"`

### Line 1041
```text
        path.write_text(code, encoding="utf-8")
```
**What it does:** ഈ വരി: Step inside `special()`: `path.write_text(code, encoding="utf-8")`

### Line 1042
```text
        print(code)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(code)`

### Line 1043
```text
        print("Saved", path)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Saved", path)`

### Line 1044
```text
        print("Kid meaning: plain words can draft starter code.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: plain words can draft starter code.")`

### Line 1045
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1046
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1047
```text
    if k == "tutor":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "tutor":`

### Line 1048
```text
        print("1) Type homework question  2) Speak question")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type homework question  2) Speak question")`

### Line 1049
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1050
```text
        q = speech_to_text(5.0) if mode == "2" else ask("Homework question: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `q = speech_to_text(5.0) if mode == "2" else ask("Homework question: ")`

### Line 1051
```text
        print("Step 1: Read carefully ->", q)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Step 1: Read carefully ->", q)`

### Line 1052
```text
        print("Step 2: Mark numbers and key words.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Step 2: Mark numbers and key words.")`

### Line 1053
```text
        print("Step 3: Choose a method.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Step 3: Choose a method.")`

### Line 1054
```text
        print("Step 4: Solve slowly.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Step 4: Solve slowly.")`

### Line 1055
```text
        print("Step 5: Check if the answer makes sense.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Step 5: Check if the answer makes sense.")`

### Line 1056
```text
        print("Guardrail: ask a teacher if still stuck.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Guardrail: ask a teacher if still stuck.")`

### Line 1057
```text
        print("Kid meaning: tutors teach steps with safety guardrails.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: tutors teach steps with safety guardrails.")`

### Line 1058
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1059
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1060
```text
    if k == "rl_grid":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "rl_grid":`

### Line 1061
```text
        grid = [list("S..."), list(".X.."), list("..X."), list("...G")]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `grid = [list("S..."), list(".X.."), list("..X."), list("...G")]`

### Line 1062
```text
        x = y = 0
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `x = y = 0`

### Line 1063
```text
        path = [(0, 0)]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = [(0, 0)]`

### Line 1064
```text
        for _ in range(20):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for _ in range(20):`

### Line 1065
```text
            if grid[y][x] == "G":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if grid[y][x] == "G":`

### Line 1066
```text
                break
```
**What it does:** ഈ വരി: Leave the nearest loop immediately.

### Line 1067
```text
            options = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `options = []`

### Line 1068
```text
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:`

### Line 1069
```text
                nx, ny = x + dx, y + dy
```
**What it does:** ഈ വരി: Step inside `special()`: `nx, ny = x + dx, y + dy`

### Line 1070
```text
                if 0 <= nx < 4 and 0 <= ny < 4 and grid[ny][nx] != "X":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if 0 <= nx < 4 and 0 <= ny < 4 and grid[ny][nx] != "X":`

### Line 1071
```text
                    options.append((abs(3 - nx) + abs(3 - ny), nx, ny))
```
**What it does:** ഈ വരി: Step inside `special()`: `options.append((abs(3 - nx) + abs(3 - ny), nx, ny))`

### Line 1072
```text
            if not options:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not options:`

### Line 1073
```text
                break
```
**What it does:** ഈ വരി: Leave the nearest loop immediately.

### Line 1074
```text
            options.sort()
```
**What it does:** ഈ വരി: Step inside `special()`: `options.sort()`

### Line 1075
```text
            _, x, y = options[0]
```
**What it does:** ഈ വരി: Step inside `special()`: `_, x, y = options[0]`

### Line 1076
```text
            path.append((x, y))
```
**What it does:** ഈ വരി: Step inside `special()`: `path.append((x, y))`

### Line 1077
```text
        print("Path:", path)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Path:", path)`

### Line 1078
```text
        for row in grid:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for row in grid:`

### Line 1079
```text
            print("".join(row))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("".join(row))`

### Line 1080
```text
        print("Kid meaning: agent prefers moves closer to goal and avoids obstacles.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: agent prefers moves closer to goal and avoids obstacles.")`

### Line 1081
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1082
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1083
```text
    if k == "smart_home":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "smart_home":`

### Line 1084
```text
        occ = ask("Anyone home? yes/no: ").lower() in {"yes", "y"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `occ = ask("Anyone home? yes/no: ").lower() in {"yes", "y"}`

### Line 1085
```text
        temp = float(ask("Outdoor temp C: ") or "30")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `temp = float(ask("Outdoor temp C: ") or "30")`

### Line 1086
```text
        day = ask("Daylight? yes/no: ").lower() in {"yes", "y"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `day = ask("Daylight? yes/no: ").lower() in {"yes", "y"}`

### Line 1087
```text
        lights = "OFF" if day or not occ else "ON"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lights = "OFF" if day or not occ else "ON"`

### Line 1088
```text
        ac = "OFF eco" if not occ else ("ON cool" if temp >= 28 else "OFF")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `ac = "OFF eco" if not occ else ("ON cool" if temp >= 28 else "OFF")`

### Line 1089
```text
        print("Lights:", lights)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Lights:", lights)`

### Line 1090
```text
        print("AC:", ac)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("AC:", ac)`

### Line 1091
```text
        print("Kid meaning: sensors + rules make eco automation.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: sensors + rules make eco automation.")`

### Line 1092
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1093
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1094
```text
    if k == "multi_agent":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "multi_agent":`

### Line 1095
```text
        ns = int(ask("Cars North-South 0-10: ") or "3")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `ns = int(ask("Cars North-South 0-10: ") or "3")`

### Line 1096
```text
        ew = int(ask("Cars East-West 0-10: ") or "5")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `ew = int(ask("Cars East-West 0-10: ") or "5")`

### Line 1097
```text
        plan = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `plan = (`

### Line 1098
```text
            "NS green longer"
```
**What it does:** ഈ വരി: Step inside `special()`: `"NS green longer"`

### Line 1099
```text
            if ns > ew
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if ns > ew`

### Line 1100
```text
            else ("EW green longer" if ew > ns else "Equal turns")
```
**What it does:** ഈ വരി: Step inside `special()`: `else ("EW green longer" if ew > ns else "Equal turns")`

### Line 1101
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1102
```text
        print("Agents agree:", plan)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Agents agree:", plan)`

### Line 1103
```text
        print("Kid meaning: multi-agent systems coordinate.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: multi-agent systems coordinate.")`

### Line 1104
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1105
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1106
```text
    if k == "health":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "health":`

### Line 1107
```text
        print("Educational only. Not medical advice.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Educational only. Not medical advice.")`

### Line 1108
```text
        print("1) Type symptoms  2) Speak symptoms")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type symptoms  2) Speak symptoms")`

### Line 1109
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1110
```text
        text = speech_to_text(5.0).lower() if mode == "2" else ask("Symptoms: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = speech_to_text(5.0).lower() if mode == "2" else ask("Symptoms: ").lower()`

### Line 1111
```text
        lab = "unknown"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "unknown"`

### Line 1112
```text
        if any(w in text for w in ["sneeze", "cough", "cold", "fever"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["sneeze", "cough", "cold", "fever"]):`

### Line 1113
```text
            lab = "cold"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "cold"`

### Line 1114
```text
        if any(w in text for w in ["itchy", "pollen", "allergy"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["itchy", "pollen", "allergy"]):`

### Line 1115
```text
            lab = "allergy"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "allergy"`

### Line 1116
```text
        if any(w in text for w in ["stomach", "vomit", "nausea"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["stomach", "vomit", "nausea"]):`

### Line 1117
```text
            lab = "stomach"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "stomach"`

### Line 1118
```text
        if any(w in text for w in ["rash", "skin"]):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if any(w in text for w in ["rash", "skin"]):`

### Line 1119
```text
            lab = "skin"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "skin"`

### Line 1120
```text
        print("Category:", DEMO_MAP.get(lab, lab))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Category:", DEMO_MAP.get(lab, lab))`

### Line 1121
```text
        print("Please see a doctor for real care.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Please see a doctor for real care.")`

### Line 1122
```text
        print("Kid meaning: models map text to rough categories, never replace doctors.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: models map text to rough categories, never replace doctors.")`

### Line 1123
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1124
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1125
```text
    if k == "budget":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "budget":`

### Line 1126
```text
        spends = []
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `spends = []`

### Line 1127
```text
        for i in range(5):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i in range(5):`

### Line 1128
```text
            cat = ask(f"Spend {i+1} category: ").lower() or "other"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `cat = ask(f"Spend {i+1} category: ").lower() or "other"`

### Line 1129
```text
            amt = float(ask("Amount: ") or "0")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `amt = float(ask("Amount: ") or "0")`

### Line 1130
```text
            spends.append((cat, amt))
```
**What it does:** ഈ വരി: Step inside `special()`: `spends.append((cat, amt))`

### Line 1131
```text
        total = sum(a for _, a in spends)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `total = sum(a for _, a in spends)`

### Line 1132
```text
        by = {}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `by = {}`

### Line 1133
```text
        for c, a in spends:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for c, a in spends:`

### Line 1134
```text
            by[c] = by.get(c, 0) + a
```
**What it does:** ഈ വരി: Step inside `special()`: `by[c] = by.get(c, 0) + a`

### Line 1135
```text
        print("Total:", total)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Total:", total)`

### Line 1136
```text
        for c, a in sorted(by.items(), key=lambda x: -x[1]):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for c, a in sorted(by.items(), key=lambda x: -x[1]):`

### Line 1137
```text
            print(f"- {c}: {a}")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(f"- {c}: {a}")`

### Line 1138
```text
        top = max(by, key=by.get) if by else "other"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `top = max(by, key=by.get) if by else "other"`

### Line 1139
```text
        print("Tip: reduce", top, "and save", round(total * 0.1, 2))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Tip: reduce", top, "and save", round(total * 0.1, 2))`

### Line 1140
```text
        print("Kid meaning: spending patterns create smart tips.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: spending patterns create smart tips.")`

### Line 1141
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1142
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1143
```text
    if k == "capstone_setup":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "capstone_setup":`

### Line 1144
```text
        problem = ask("School/village problem: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `problem = ask("School/village problem: ")`

### Line 1145
```text
        users = ask("Who is helped: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `users = ask("Who is helped: ")`

### Line 1146
```text
        data = ask("What data/signals: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `data = ask("What data/signals: ")`

### Line 1147
```text
        model = ask("AI idea vision/nlp/rules: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `model = ask("AI idea vision/nlp/rules: ")`

### Line 1148
```text
        plan = (
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `plan = (`

### Line 1149
```text
            "MEGA AI APP PLAN\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"MEGA AI APP PLAN\n"`

### Line 1150
```text
            f"Problem: {problem}\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"Problem: {problem}\n"`

### Line 1151
```text
            f"Users: {users}\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"Users: {users}\n"`

### Line 1152
```text
            f"Data: {data}\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"Data: {data}\n"`

### Line 1153
```text
            f"AI idea: {model}\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `f"AI idea: {model}\n"`

### Line 1154
```text
            "MVP: input -> AI prediction -> result -> history\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"MVP: input -> AI prediction -> result -> history\n"`

### Line 1155
```text
            "Next: prototype and test with 3 friends.\n"
```
**What it does:** ഈ വരി: Step inside `special()`: `"Next: prototype and test with 3 friends.\n"`

### Line 1156
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1157
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 1158
```text
        path = OUT / "mega_plan.txt"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = OUT / "mega_plan.txt"`

### Line 1159
```text
        path.write_text(plan, encoding="utf-8")
```
**What it does:** ഈ വരി: Step inside `special()`: `path.write_text(plan, encoding="utf-8")`

### Line 1160
```text
        print(plan)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(plan)`

### Line 1161
```text
        print("Saved", path)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Saved", path)`

### Line 1162
```text
        print("Kid meaning: great AI apps start with a clear plan.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: great AI apps start with a clear plan.")`

### Line 1163
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1164
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1165
```text
    if k == "capstone_polish":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "capstone_polish":`

### Line 1166
```text
        items = [
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `items = [`

### Line 1167
```text
            "App runs without crash",
```
**What it does:** ഈ വരി: Step inside `special()`: `"App runs without crash",`

### Line 1168
```text
            "README explains usage",
```
**What it does:** ഈ വരി: Step inside `special()`: `"README explains usage",`

### Line 1169
```text
            "Sample data included",
```
**What it does:** ഈ വരി: Step inside `special()`: `"Sample data included",`

### Line 1170
```text
            "Privacy warning added",
```
**What it does:** ഈ വരി: Step inside `special()`: `"Privacy warning added",`

### Line 1171
```text
            "Demo script practiced",
```
**What it does:** ഈ വരി: Step inside `special()`: `"Demo script practiced",`

### Line 1172
```text
        ]
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1173
```text
        st = {}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `st = {}`

### Line 1174
```text
        for i, it in enumerate(items, 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i, it in enumerate(items, 1):`

### Line 1175
```text
            st[it] = ask(f"{i}) {it} done? yes/no: ").lower() in {"yes", "y"}
```
**What it does:** ഈ വരി: Step inside `special()`: `st[it] = ask(f"{i}) {it} done? yes/no: ").lower() in {"yes", "y"}`

### Line 1176
```text
        ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 1177
```text
        path = OUT / "polish_checklist.json"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = OUT / "polish_checklist.json"`

### Line 1178
```text
        path.write_text(json.dumps(st, indent=2), encoding="utf-8")
```
**What it does:** ഈ വരി: Step inside `special()`: `path.write_text(json.dumps(st, indent=2), encoding="utf-8")`

### Line 1179
```text
        print("Ready score:", sum(1 for v in st.values() if v), "/", len(items))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Ready score:", sum(1 for v in st.values() if v), "/", len(items))`

### Line 1180
```text
        print("Saved", path)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Saved", path)`

### Line 1181
```text
        print("Kid meaning: polish makes projects presentation-ready.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: polish makes projects presentation-ready.")`

### Line 1182
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1183
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1184
```text
    if k == "auth_voice":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "auth_voice":`

### Line 1185
```text
        print("Demo owner passphrase: open sesame")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Demo owner passphrase: open sesame")`

### Line 1186
```text
        print("1) Type passphrase + style")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type passphrase + style")`

### Line 1187
```text
        print("2) Live mic: record voice fingerprint + type passphrase")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("2) Live mic: record voice fingerprint + type passphrase")`

### Line 1188
```text
        print("3) Speak passphrase (speech-to-text) + mic fingerprint")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("3) Speak passphrase (speech-to-text) + mic fingerprint")`

### Line 1189
```text
        mode = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `mode = ask("Choose: ")`

### Line 1190
```text
        if mode == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if mode == "2":`

### Line 1191
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1192
```text
                wav = record_microphone(2.5)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `wav = record_microphone(2.5)`

### Line 1193
```text
                feats = load_audio_features(wav)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_audio_features(wav)`

### Line 1194
```text
                # Owner style heuristic: mid energy + mid zcr ≈ style 2
```
**What it does:** ഈ വരി: Comment for humans: Owner style heuristic: mid energy + mid zcr ≈ style 2

### Line 1195
```text
                style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)`

### Line 1196
```text
                style_score = max(1, min(3, style_score))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style_score = max(1, min(3, style_score))`

### Line 1197
```text
                print("Voice style estimate from mic:", style_score)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Voice style estimate from mic:", style_score)`

### Line 1198
```text
                said = ask("Passphrase (type): ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `said = ask("Passphrase (type): ").lower()`

### Line 1199
```text
                style = str(style_score)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style = str(style_score)`

### Line 1200
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1201
```text
                print("Mic failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Mic failed:", exc)`

### Line 1202
```text
                said = ask("Passphrase: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `said = ask("Passphrase: ").lower()`

### Line 1203
```text
                style = ask("Voice style number 1-3 (owner=2): ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style = ask("Voice style number 1-3 (owner=2): ")`

### Line 1204
```text
        elif mode == "3":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif mode == "3":`

### Line 1205
```text
            said = speech_to_text(3.0).lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `said = speech_to_text(3.0).lower()`

### Line 1206
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1207
```text
                wav = record_microphone(2.0)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `wav = record_microphone(2.0)`

### Line 1208
```text
                feats = load_audio_features(wav)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_audio_features(wav)`

### Line 1209
```text
                style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style_score = 1 + int(feats.get("mean", 0) * 2 + feats.get("zcr", 0) * 2)`

### Line 1210
```text
                style = str(max(1, min(3, style_score)))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style = str(max(1, min(3, style_score)))`

### Line 1211
```text
                print("Voice style estimate:", style)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Voice style estimate:", style)`

### Line 1212
```text
            except Exception:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1213
```text
                style = ask("Voice style number 1-3 (owner=2): ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style = ask("Voice style number 1-3 (owner=2): ")`

### Line 1214
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1215
```text
            said = ask("Passphrase: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `said = ask("Passphrase: ").lower()`

### Line 1216
```text
            style = ask("Voice style number 1-3 (owner=2): ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `style = ask("Voice style number 1-3 (owner=2): ")`

### Line 1217
```text
        print("UNLOCKED" if said == "open sesame" and style == "2" else "LOCKED")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("UNLOCKED" if said == "open sesame" and style == "2" else "LOCKED")`

### Line 1218
```text
        print("Kid meaning: secret words + voice fingerprint style unlock access.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: secret words + voice fingerprint style unlock access.")`

### Line 1219
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1220
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1221
```text
    if k == "vision_overlay":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "vision_overlay":`

### Line 1222
```text
        print("1) Demo sample  2) Camera live  3) File path")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Demo sample  2) Camera live  3) File path")`

### Line 1223
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1224
```text
        path = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = None`

### Line 1225
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1226
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1227
```text
                path = capture_from_camera("Face the camera — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera("Face the camera — SPACE=snap")`

### Line 1228
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1229
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1230
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1231
```text
            feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1232
```text
        elif c == "3":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 1233
```text
            path = Path(ask("Path: ")).expanduser()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1234
```text
            if not path.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1235
```text
                print("File not found")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("File not found")`

### Line 1236
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1237
```text
            feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1238
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1239
```text
            item = pick_sample(training)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1240
```text
            if not item:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1241
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1242
```text
            _, feats, path = item
```
**What it does:** ഈ വരി: Step inside `special()`: `_, feats, path = item`

### Line 1243
```text
        print("Using", path.name if path else "?")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Using", path.name if path else "?")`

### Line 1244
```text
        print("Eye-line estimate y=", round(0.35 + feats.get("mean", 0) * 0.05, 3))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Eye-line estimate y=", round(0.35 + feats.get("mean", 0) * 0.05, 3))`

### Line 1245
```text
        if Image is not None and path is not None and path.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if Image is not None and path is not None and path.exists():`

### Line 1246
```text
            img = Image.open(path).convert("RGB").resize((128, 128))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `img = Image.open(path).convert("RGB").resize((128, 128))`

### Line 1247
```text
            d = ImageDraw.Draw(img)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `d = ImageDraw.Draw(img)`

### Line 1248
```text
            d.rectangle((30, 40, 55, 55), outline=(20, 20, 200), width=2)
```
**What it does:** ഈ വരി: Step inside `special()`: `d.rectangle((30, 40, 55, 55), outline=(20, 20, 200), width=2)`

### Line 1249
```text
            d.rectangle((73, 40, 98, 55), outline=(20, 20, 200), width=2)
```
**What it does:** ഈ വരി: Step inside `special()`: `d.rectangle((73, 40, 98, 55), outline=(20, 20, 200), width=2)`

### Line 1250
```text
            d.line((55, 48, 73, 48), fill=(20, 20, 200), width=2)
```
**What it does:** ഈ വരി: Step inside `special()`: `d.line((55, 48, 73, 48), fill=(20, 20, 200), width=2)`

### Line 1251
```text
            ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 1252
```text
            outp = OUT / "glasses_preview.png"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `outp = OUT / "glasses_preview.png"`

### Line 1253
```text
            img.save(outp)
```
**What it does:** ഈ വരി: Step inside `special()`: `img.save(outp)`

### Line 1254
```text
            print("Preview:", outp)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Preview:", outp)`

### Line 1255
```text
        print("Kid meaning: face points help place AR glasses.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: face points help place AR glasses.")`

### Line 1256
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1257
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1258
```text
    if k == "vision_count":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "vision_count":`

### Line 1259
```text
        print("1) Count demo samples  2) Live camera snap (counts as +1 item)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Count demo samples  2) Live camera snap (counts as +1 item)")`

### Line 1260
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1261
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1262
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1263
```text
                path = capture_from_camera("Hold item in green box — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera("Hold item in green box — SPACE=snap")`

### Line 1264
```text
                print("Detected item frame:", path.name)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Detected item frame:", path.name)`

### Line 1265
```text
                print("Total live detections this run: 1")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Total live detections this run: 1")`

### Line 1266
```text
                print("(In factories, each frame crossing a line adds one.)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("(In factories, each frame crossing a line adds one.)")`

### Line 1267
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1268
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1269
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1270
```text
        for i, (_, _, path) in enumerate(training, 1):
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for i, (_, _, path) in enumerate(training, 1):`

### Line 1271
```text
            print("Item", i, path.name)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Item", i, path.name)`

### Line 1272
```text
        print("Total:", len(training))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Total:", len(training))`

### Line 1273
```text
        print("Kid meaning: each detection adds one to the counter.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: each detection adds one to the counter.")`

### Line 1274
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1275
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1276
```text
    if k == "vision_motion":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "vision_motion":`

### Line 1277
```text
        print("1) Compare two demo samples  2) Live: two camera snaps")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Compare two demo samples  2) Live: two camera snaps")`

### Line 1278
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1279
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1280
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1281
```text
                print("Snap 1 — empty / still scene")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Snap 1 — empty / still scene")`

### Line 1282
```text
                p1 = capture_from_camera("STILL scene — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `p1 = capture_from_camera("STILL scene — SPACE=snap")`

### Line 1283
```text
                print("Snap 2 — move or add object")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Snap 2 — move or add object")`

### Line 1284
```text
                p2 = capture_from_camera("MOTION scene — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `p2 = capture_from_camera("MOTION scene — SPACE=snap")`

### Line 1285
```text
                d = feat_dist(load_image_features(p1), load_image_features(p2))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `d = feat_dist(load_image_features(p1), load_image_features(p2))`

### Line 1286
```text
                lab = "motion" if d > 0.05 else "still"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "motion" if d > 0.05 else "still"`

### Line 1287
```text
                print("Difference:", round(d, 4))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Difference:", round(d, 4))`

### Line 1288
```text
                print("Result:", DEMO_MAP.get(lab, lab))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Result:", DEMO_MAP.get(lab, lab))`

### Line 1289
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1290
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1291
```text
            print("Kid meaning: large frame differences mean motion.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: large frame differences mean motion.")`

### Line 1292
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1293
```text
        if len(training) < 2:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if len(training) < 2:`

### Line 1294
```text
            print("Need at least 2 samples")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Need at least 2 samples")`

### Line 1295
```text
            return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1296
```text
        d = feat_dist(training[0][1], training[1][1])
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `d = feat_dist(training[0][1], training[1][1])`

### Line 1297
```text
        lab = "motion" if d > 0.05 else "still"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `lab = "motion" if d > 0.05 else "still"`

### Line 1298
```text
        print("Difference:", round(d, 4))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Difference:", round(d, 4))`

### Line 1299
```text
        print("Result:", DEMO_MAP.get(lab, lab))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Result:", DEMO_MAP.get(lab, lab))`

### Line 1300
```text
        print("Kid meaning: large frame differences mean motion.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: large frame differences mean motion.")`

### Line 1301
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1302
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1303
```text
    if k == "vision_measure":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "vision_measure":`

### Line 1304
```text
        print("1) Demo sample  2) Camera live  3) File path")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Demo sample  2) Camera live  3) File path")`

### Line 1305
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1306
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1307
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1308
```text
                path = capture_from_camera("Stand in frame — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera("Stand in frame — SPACE=snap")`

### Line 1309
```text
                feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1310
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1311
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1312
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1313
```text
        elif c == "3":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 1314
```text
            path = Path(ask("Path: ")).expanduser()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1315
```text
            if not path.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1316
```text
                print("Missing file")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Missing file")`

### Line 1317
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1318
```text
            feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1319
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1320
```text
            item = pick_sample(training)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1321
```text
            if not item:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1322
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1323
```text
            _, feats, path = item
```
**What it does:** ഈ വരി: Step inside `special()`: `_, feats, path = item`

### Line 1324
```text
        height = round(120 + feats.get("edge", 0) * 80, 1)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `height = round(120 + feats.get("edge", 0) * 80, 1)`

### Line 1325
```text
        arm = round(height * 0.98, 1)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `arm = round(height * 0.98, 1)`

### Line 1326
```text
        print("Image:", path.name if path else "?")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Image:", path.name if path else "?")`

### Line 1327
```text
        print("Relative height units:", height)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Relative height units:", height)`

### Line 1328
```text
        print("Relative arm span units:", arm)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Relative arm span units:", arm)`

### Line 1329
```text
        print("Kid meaning: body boxes become measurements with calibration.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: body boxes become measurements with calibration.")`

### Line 1330
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1331
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1332
```text
    if k == "music_gesture":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "music_gesture":`

### Line 1333
```text
        print("1) Type hand zone 1-5  2) Camera: map brightness band to zone")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Type hand zone 1-5  2) Camera: map brightness band to zone")`

### Line 1334
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1335
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1336
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1337
```text
                path = capture_from_camera("Move hand left/right — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera("Move hand left/right — SPACE=snap")`

### Line 1338
```text
                feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1339
```text
                # Map mean brightness / edge into zone 1-5
```
**What it does:** ഈ വരി: Comment for humans: Map mean brightness / edge into zone 1-5

### Line 1340
```text
                zone_n = 1 + int(min(4, max(0, feats.get("mean", 0.5) * 5)))
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `zone_n = 1 + int(min(4, max(0, feats.get("mean", 0.5) * 5)))`

### Line 1341
```text
                zone = str(zone_n)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `zone = str(zone_n)`

### Line 1342
```text
                print("Estimated zone from image:", zone)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Estimated zone from image:", zone)`

### Line 1343
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1344
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1345
```text
                zone = ask("Hand zone 1-5: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `zone = ask("Hand zone 1-5: ")`

### Line 1346
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1347
```text
            zone = ask("Hand zone 1-5: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `zone = ask("Hand zone 1-5: ")`

### Line 1348
```text
        notes = {"1": "C", "2": "D", "3": "E", "4": "F", "5": "G"}
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `notes = {"1": "C", "2": "D", "3": "E", "4": "F", "5": "G"}`

### Line 1349
```text
        print("Playing:", notes.get(zone, "C"))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Playing:", notes.get(zone, "C"))`

### Line 1350
```text
        print("Kid meaning: gesture zones map to notes.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: gesture zones map to notes.")`

### Line 1351
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1352
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1353
```text
    if k in ("vision_match", "vision_match_db"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k in ("vision_match", "vision_match_db"):`

### Line 1354
```text
        print("1) Demo sample  2) Camera live  3) File path")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Demo sample  2) Camera live  3) File path")`

### Line 1355
```text
        c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1356
```text
        if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1357
```text
            try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1358
```text
                path = capture_from_camera("Face camera — SPACE=snap")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera("Face camera — SPACE=snap")`

### Line 1359
```text
                feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1360
```text
            except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1361
```text
                print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1362
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1363
```text
        elif c == "3":
```
**What it does:** ഈ വരി: Else-if branch: another condition to check. Code: `elif c == "3":`

### Line 1364
```text
            path = Path(ask("Path: ")).expanduser()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1365
```text
            if not path.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1366
```text
                print("Missing file")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Missing file")`

### Line 1367
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1368
```text
            feats = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `feats = load_image_features(path)`

### Line 1369
```text
        else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1370
```text
            item = pick_sample(training)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1371
```text
            if not item:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1372
```text
                return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1373
```text
            _, feats, path = item
```
**What it does:** ഈ വരി: Step inside `special()`: `_, feats, path = item`

### Line 1374
```text
        lab, conf, nearest = classify(feats, training)
```
**What it does:** ഈ വരി: Step inside `special()`: `lab, conf, nearest = classify(feats, training)`

### Line 1375
```text
        print("Image:", path.name if path else "?")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Image:", path.name if path else "?")`

### Line 1376
```text
        print("Match:", lab, f"({conf:.0%})")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Match:", lab, f"({conf:.0%})")`

### Line 1377
```text
        print("Nearest:", nearest)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Nearest:", nearest)`

### Line 1378
```text
        if k == "vision_match_db":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if k == "vision_match_db":`

### Line 1379
```text
            ensure_out()
```
**What it does:** ഈ വരി: Step inside `special()`: `ensure_out()`

### Line 1380
```text
            att = OUT / "attendance.csv"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `att = OUT / "attendance.csv"`

### Line 1381
```text
            new = not att.exists()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `new = not att.exists()`

### Line 1382
```text
            with att.open("a", newline="", encoding="utf-8") as f:
```
**What it does:** ഈ വരി: Open a resource (file/mic) safely and close it automatically. `with att.open("a", newline="", encoding="utf-8") as f:`

### Line 1383
```text
                w = csv.writer(f)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `w = csv.writer(f)`

### Line 1384
```text
                if new:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if new:`

### Line 1385
```text
                    w.writerow(["name", "status"])
```
**What it does:** ഈ വരി: Step inside `special()`: `w.writerow(["name", "status"])`

### Line 1386
```text
                w.writerow([lab, "present"])
```
**What it does:** ഈ വരി: Step inside `special()`: `w.writerow([lab, "present"])`

### Line 1387
```text
            print("Attendance:", att)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Attendance:", att)`

### Line 1388
```text
        print("Kid meaning: feature vectors match identities in a tiny database.")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Kid meaning: feature vectors match identities in a tiny database.")`

### Line 1389
```text
        return True
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return True`

### Line 1390
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1391
```text
    return False
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return False`

### Line 1392
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1393
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1394
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 1395
```text
# Main menu — demo + file + live camera + live mic
```
**What it does:** ഈ വരി: Comment for humans: Main menu — demo + file + live camera + live mic

### Line 1396
```text
# ---------------------------------------------------------------------------
```
**What it does:** ഈ വരി: Comment for humans: ---------------------------------------------------------------------------

### Line 1397
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1398
```text
def main():
```
**What it does:** ഈ വരി: Program entry: show tools, load samples, run menu or special kind.

### Line 1399
```text
    print(TITLE)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print(TITLE)`

### Line 1400
```text
    print("Concept:", CONCEPT)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Concept:", CONCEPT)`

### Line 1401
```text
    print_live_status()
```
**What it does:** ഈ വരി: Step inside `main()`: `print_live_status()`

### Line 1402
```text
    training = collect_training()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `training = collect_training()`

### Line 1403
```text
    print("Training items:", len(training))
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Training items:", len(training))`

### Line 1404
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1405
```text
    # Kind-specific apps (may include their own live sub-menus)
```
**What it does:** ഈ വരി: Comment for humans: Kind-specific apps (may include their own live sub-menus)

### Line 1406
```text
    if special(training):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if special(training):`

### Line 1407
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1408
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1409
```text
    # Generic classifier apps
```
**What it does:** ഈ വരി: Comment for humans: Generic classifier apps

### Line 1410
```text
    print("")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("")`

### Line 1411
```text
    print("1) Demo sample")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("1) Demo sample")`

### Line 1412
```text
    print("2) File path or typed text")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("2) File path or typed text")`

### Line 1413
```text
    if KIND in VISION_KINDS or KIND.startswith("vision") or KIND.startswith("tf_"):
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if KIND in VISION_KINDS or KIND.startswith("vision") or KIND.startswith("tf_"):`

### Line 1414
```text
        print("3) Camera live (webcam snap)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("3) Camera live (webcam snap)")`

### Line 1415
```text
    else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1416
```text
        print("3) Camera live (optional — for image projects)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("3) Camera live (optional — for image projects)")`

### Line 1417
```text
    if KIND in AUDIO_KINDS or KIND in SPEECH_TEXT_KINDS or KIND == "text_class":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if KIND in AUDIO_KINDS or KIND in SPEECH_TEXT_KINDS or KIND == "text_class":`

### Line 1418
```text
        print("4) Mic live (record / speech)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("4) Mic live (record / speech)")`

### Line 1419
```text
    else:
```
**What it does:** ഈ വരി: Else branch: runs when the matching if condition was false.

### Line 1420
```text
        print("4) Mic live (optional — for audio/voice projects)")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("4) Mic live (optional — for audio/voice projects)")`

### Line 1421
```text
    print("5) Quit")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("5) Quit")`

### Line 1422
```text
    c = ask("Choose: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `c = ask("Choose: ")`

### Line 1423
```text
    if c == "5":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "5":`

### Line 1424
```text
        print("Bye!")
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Bye!")`

### Line 1425
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1426
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1427
```text
    source = "demo"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `source = "demo"`

### Line 1428
```text
    features = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = None`

### Line 1429
```text
    path = None
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = None`

### Line 1430
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1431
```text
    text_kinds = {
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text_kinds = {`

### Line 1432
```text
        "text_class",
```
**What it does:** ഈ വരി: Step inside `main()`: `"text_class",`

### Line 1433
```text
        "dashboard",
```
**What it does:** ഈ വരി: Step inside `main()`: `"dashboard",`

### Line 1434
```text
        "assistant",
```
**What it does:** ഈ വരി: Step inside `main()`: `"assistant",`

### Line 1435
```text
        "writing",
```
**What it does:** ഈ വരി: Step inside `main()`: `"writing",`

### Line 1436
```text
        "chatbot",
```
**What it does:** ഈ വരി: Step inside `main()`: `"chatbot",`

### Line 1437
```text
        "translate",
```
**What it does:** ഈ വരി: Step inside `main()`: `"translate",`

### Line 1438
```text
        "qa",
```
**What it does:** ഈ വരി: Step inside `main()`: `"qa",`

### Line 1439
```text
        "tutor",
```
**What it does:** ഈ വരി: Step inside `main()`: `"tutor",`

### Line 1440
```text
        "prompt_arena",
```
**What it does:** ഈ വരി: Step inside `main()`: `"prompt_arena",`

### Line 1441
```text
    }
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1442
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1443
```text
    if c == "3":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "3":`

### Line 1444
```text
        # Live camera path
```
**What it does:** ഈ വരി: Comment for humans: Live camera path

### Line 1445
```text
        try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1446
```text
            path = capture_from_camera()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = capture_from_camera()`

### Line 1447
```text
            source = str(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `source = str(path)`

### Line 1448
```text
            features = load_image_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = load_image_features(path)`

### Line 1449
```text
            classify_path_or_features(path, features, training, source)
```
**What it does:** ഈ വരി: Step inside `main()`: `classify_path_or_features(path, features, training, source)`

### Line 1450
```text
        except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1451
```text
            print("Camera failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Camera failed:", exc)`

### Line 1452
```text
            again = ask("Try demo mode instead? yes/no: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `again = ask("Try demo mode instead? yes/no: ").lower()`

### Line 1453
```text
            if again in {"yes", "y"}:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if again in {"yes", "y"}:`

### Line 1454
```text
                item = pick_sample(training)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1455
```text
                if not item:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1456
```text
                    return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1457
```text
                _, features, path = item
```
**What it does:** ഈ വരി: Step inside `main()`: `_, features, path = item`

### Line 1458
```text
                classify_path_or_features(path, features, training, str(path))
```
**What it does:** ഈ വരി: Step inside `main()`: `classify_path_or_features(path, features, training, str(path))`

### Line 1459
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1460
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1461
```text
    if c == "4":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "4":`

### Line 1462
```text
        # Live mic / speech path
```
**What it does:** ഈ വരി: Comment for humans: Live mic / speech path

### Line 1463
```text
        if KIND in SPEECH_TEXT_KINDS or KIND == "text_class":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if KIND in SPEECH_TEXT_KINDS or KIND == "text_class":`

### Line 1464
```text
            text = speech_to_text(4.0)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = speech_to_text(4.0)`

### Line 1465
```text
            features = text_features(text)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = text_features(text)`

### Line 1466
```text
            source = "live_speech:" + text[:40]
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `source = "live_speech:" + text[:40]`

### Line 1467
```text
            for L in LABELS:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for L in LABELS:`

### Line 1468
```text
                if L.replace("_", " ") in text.lower() or L in text.lower():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if L.replace("_", " ") in text.lower() or L in text.lower():`

### Line 1469
```text
                    print_result(source, L, 0.9, "keyword", features)
```
**What it does:** ഈ വരി: Step inside `main()`: `print_result(source, L, 0.9, "keyword", features)`

### Line 1470
```text
                    return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1471
```text
            lab, conf, nearest = classify(
```
**What it does:** ഈ വരി: Step inside `main()`: `lab, conf, nearest = classify(`

### Line 1472
```text
                features,
```
**What it does:** ഈ വരി: Step inside `main()`: `features,`

### Line 1473
```text
                training or [(L, text_features(L), Path(L)) for L in LABELS],
```
**What it does:** ഈ വരി: Step inside `main()`: `training or [(L, text_features(L), Path(L)) for L in LABELS],`

### Line 1474
```text
            )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1475
```text
            print_result(source, lab, conf, nearest, features)
```
**What it does:** ഈ വരി: Step inside `main()`: `print_result(source, lab, conf, nearest, features)`

### Line 1476
```text
            return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1477
```text
        # Pure audio fingerprint projects
```
**What it does:** ഈ വരി: Comment for humans: Pure audio fingerprint projects

### Line 1478
```text
        try:
```
**What it does:** ഈ വരി: Start a try block: attempt optional code that might fail (missing package).

### Line 1479
```text
            path = record_microphone(3.0)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = record_microphone(3.0)`

### Line 1480
```text
            source = str(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `source = str(path)`

### Line 1481
```text
            features = load_audio_features(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = load_audio_features(path)`

### Line 1482
```text
            classify_path_or_features(path, features, training, source)
```
**What it does:** ഈ വരി: Step inside `main()`: `classify_path_or_features(path, features, training, source)`

### Line 1483
```text
        except Exception as exc:
```
**What it does:** ഈ വരി: If the try block fails, run this recovery path instead of crashing.

### Line 1484
```text
            print("Mic failed:", exc)
```
**What it does:** ഈ വരി: Show a message on the screen for the student. `print("Mic failed:", exc)`

### Line 1485
```text
            again = ask("Use a demo sample instead? yes/no: ").lower()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `again = ask("Use a demo sample instead? yes/no: ").lower()`

### Line 1486
```text
            if again in {"yes", "y"}:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if again in {"yes", "y"}:`

### Line 1487
```text
                item = pick_sample(training)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1488
```text
                if item:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if item:`

### Line 1489
```text
                    _, features, path = item
```
**What it does:** ഈ വരി: Step inside `main()`: `_, features, path = item`

### Line 1490
```text
                    classify_path_or_features(path, features, training, str(path))
```
**What it does:** ഈ വരി: Step inside `main()`: `classify_path_or_features(path, features, training, str(path))`

### Line 1491
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1492
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1493
```text
    if c == "2" and KIND in text_kinds:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2" and KIND in text_kinds:`

### Line 1494
```text
        text = ask("Type text: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = ask("Type text: ")`

### Line 1495
```text
        features = text_features(text)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = text_features(text)`

### Line 1496
```text
        source = "typed_text"
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `source = "typed_text"`

### Line 1497
```text
        for L in LABELS:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for L in LABELS:`

### Line 1498
```text
            if L.replace("_", " ") in text.lower() or L in text.lower():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if L.replace("_", " ") in text.lower() or L in text.lower():`

### Line 1499
```text
                print_result(source, L, 0.9, "keyword", features)
```
**What it does:** ഈ വരി: Step inside `main()`: `print_result(source, L, 0.9, "keyword", features)`

### Line 1500
```text
                return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1501
```text
        lab, conf, nearest = classify(
```
**What it does:** ഈ വരി: Step inside `main()`: `lab, conf, nearest = classify(`

### Line 1502
```text
            features,
```
**What it does:** ഈ വരി: Step inside `main()`: `features,`

### Line 1503
```text
            training or [(L, text_features(L), Path(L)) for L in LABELS],
```
**What it does:** ഈ വരി: Step inside `main()`: `training or [(L, text_features(L), Path(L)) for L in LABELS],`

### Line 1504
```text
        )
```
**What it does:** ഈ വരി: Closing bracket for a multi-line expression started above.

### Line 1505
```text
        print_result(source, lab, conf, nearest, features)
```
**What it does:** ഈ വരി: Step inside `main()`: `print_result(source, lab, conf, nearest, features)`

### Line 1506
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1507
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1508
```text
    if c == "2":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if c == "2":`

### Line 1509
```text
        path = Path(ask("Path: ")).expanduser()
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `path = Path(ask("Path: ")).expanduser()`

### Line 1510
```text
        if not path.exists():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not path.exists():`

### Line 1511
```text
            text = ask("File missing. Type a label/description instead: ")
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `text = ask("File missing. Type a label/description instead: ")`

### Line 1512
```text
            for L in LABELS:
```
**What it does:** ഈ വരി: Loop: repeat the indented block for each item. `for L in LABELS:`

### Line 1513
```text
                if L in text.lower():
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if L in text.lower():`

### Line 1514
```text
                    print_result("typed", L, 0.9, "keyword", text_features(text))
```
**What it does:** ഈ വരി: Step inside `main()`: `print_result("typed", L, 0.9, "keyword", text_features(text))`

### Line 1515
```text
                    return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1516
```text
            features = text_features(text)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `features = text_features(text)`

### Line 1517
```text
            lab, conf, nearest = classify(features, training)
```
**What it does:** ഈ വരി: Step inside `main()`: `lab, conf, nearest = classify(features, training)`

### Line 1518
```text
            print_result("typed", lab, conf, nearest, features)
```
**What it does:** ഈ വരി: Step inside `main()`: `print_result("typed", lab, conf, nearest, features)`

### Line 1519
```text
            return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1520
```text
        source = str(path)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `source = str(path)`

### Line 1521
```text
        classify_path_or_features(path, None, training, source)
```
**What it does:** ഈ വരി: Step inside `main()`: `classify_path_or_features(path, None, training, source)`

### Line 1522
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1523
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1524
```text
    # Default: demo sample
```
**What it does:** ഈ വരി: Comment for humans: Default: demo sample

### Line 1525
```text
    item = pick_sample(training)
```
**What it does:** ഈ വരി: Store a value in a variable for later use. `item = pick_sample(training)`

### Line 1526
```text
    if not item:
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if not item:`

### Line 1527
```text
        return
```
**What it does:** ഈ വരി: Exit this function and send a value back to the caller. `return`

### Line 1528
```text
    _, features, path = item
```
**What it does:** ഈ വരി: Step inside `main()`: `_, features, path = item`

### Line 1529
```text
    classify_path_or_features(path, features, training, str(path))
```
**What it does:** ഈ വരി: Step inside `main()`: `classify_path_or_features(path, features, training, str(path))`

### Line 1530
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1531
```text
 
```
**What it does:** ഈ വരി: Blank line — keeps the code readable.

### Line 1532
```text
if __name__ == "__main__":
```
**What it does:** ഈ വരി: Decision: run the next indented block only when this condition is true. `if __name__ == "__main__":`

### Line 1533
```text
    main()
```
**What it does:** ഈ വരി: Step inside `main()`: `main()`

