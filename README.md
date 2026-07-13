# Project 33 — Wikipedia QA Bot

**Concept:** Information retrieval

Answer questions from a small local paragraph knowledge base.

## Run

### Windows
```bat
setup.bat
py -3 main.py
```

### Mac/Linux
```bash
chmod +x setup.sh
./setup.sh
python3 main.py
```

### R twin
```bash
Rscript main.R
```

Either language alone works.

## Files
- `main.py` / `main.R` / `meta.json`
- `generate_samples.py`
- `sample_data/`
- `LINE_BY_LINE_EN.md`, `LINE_BY_LINE_ML.md`, `LINE_BY_LINE_BOTH.md`
- `setup.bat` / `setup.sh`

## Modes

| Mode | What it does | Needs |
|------|----------------|-------|
| **1) Demo sample** | Uses built-in `sample_data/` files | Pillow (images) |
| **2) File / typed text** | Your own image, `.wav`, or typed words | Pillow for images |
| **3) Camera live** | Webcam snap → classify / overlay | `opencv-python` + camera |
| **4) Mic live** | Record audio or speech-to-text | `sounddevice` + `numpy`; speech uses `SpeechRecognition` |

If a live tool is missing, the program prints an install tip and lets you fall back to demo/type.

### One-time package install
```bat
python -m pip install -r requirements.txt
```

Or with the Windows launcher:
```bat
py -3 -m pip install -r requirements.txt
```

## Privacy
Camera photos and mic clips are saved only under this project's `output/` folder on your computer.
