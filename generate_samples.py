#!/usr/bin/env python3
from pathlib import Path
import json, math, struct, wave
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
META = json.loads((ROOT / "meta.json").read_text(encoding="utf-8"))
SAMPLE = ROOT / "sample_data"
LABELS = META.get("labels", [])
KIND = META.get("kind", "vision_class")


def png(path, rgb, label):
    img = Image.new("RGB", (64, 64), rgb)
    d = ImageDraw.Draw(img)
    d.rectangle((4, 4, 59, 59), outline=(20, 20, 20), width=2)
    d.ellipse((16, 16, 48, 48), outline=(20, 20, 20), width=2)
    d.text((8, 50), str(label)[:8], fill=(10, 10, 10))
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)


def wav(path, kind):
    path.parent.mkdir(parents=True, exist_ok=True)
    fr, n = 8000, 4000
    base = {
        "dog": 180,
        "cat": 600,
        "cow": 120,
        "bird": 1400,
        "siren": 700,
        "traffic": 100,
    }.get(kind, 300)
    with wave.open(str(path), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(fr)
        frames = bytearray()
        for i in range(n):
            t = i / fr
            f = base + (200 * math.sin(2 * math.pi * 3 * t) if kind == "siren" else 0)
            frames += struct.pack("<h", int(math.sin(2 * math.pi * f * t) * 12000))
        w.writeframes(frames)


def main():
    if KIND == "portfolio":
        SAMPLE.mkdir(parents=True, exist_ok=True)
        (SAMPLE / "readme.txt").write_text("checklist project\n", encoding="utf-8")
        print("Samples ready")
        return
    if KIND == "audio_class":
        for lab in LABELS:
            wav(SAMPLE / lab / f"{lab}_1.wav", lab)
            wav(SAMPLE / lab / f"{lab}_2.wav", lab)
    else:
        colors = [
            (220, 80, 80),
            (80, 180, 90),
            (80, 120, 220),
            (220, 180, 60),
            (160, 90, 200),
            (40, 40, 40),
        ]
        for i, lab in enumerate(LABELS):
            c = colors[i % len(colors)]
            png(SAMPLE / lab / f"{lab}_1.png", c, lab)
            png(
                SAMPLE / lab / f"{lab}_2.png",
                tuple(max(0, x - 20) for x in c),
                lab,
            )
    print("Samples ready")


if __name__ == "__main__":
    main()
