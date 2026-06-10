
# Empathy Engine

**Emotion-Aware Text-to-Speech · 100% Free · Runs Locally**

No ElevenLabs. No Google Cloud billing. No paid APIs of any kind.

---

## Features

- Emotion detection — `j-hartmann/emotion-english-distilroberta-base` via HuggingFace Transformers
- Intensity scoring — model confidence + exclamation marks + capitalized words
- Voice modulation — pitch, rate, volume dynamically scaled by emotion × intensity
- TTS engines — Coqui TTS (primary, high quality) → pyttsx3 (fallback, offline)
- FFmpeg integration — applies pitch/rate/volume effects on Coqui output
- Emotion confidence bar chart + voice parameter radar chart (Chart.js)
- Generation history (last 20 entries)
- Dark / Light theme toggle
- TTS engine indicator badge
- Keyboard shortcut: Ctrl+Enter

---

## Architecture

```
Browser  →  FastAPI (main.py)
                ├── emotion_detector.py   HuggingFace pipeline
                ├── intensity.py          punctuation + caps scoring
                ├── emotion_mapper.py     emotion → voice params
                └── tts_service.py        Coqui → pyttsx3 + FFmpeg FX
                                                │
                                          static/audio/*.wav / *.mp3
```

---

## Emotion → Voice Mapping

```
pitch  = base + (intensity × pitch_modifier)
rate   = base + (intensity × rate_modifier)
volume = base + (intensity × volume_modifier)
```

| Emotion  | Rate    | Pitch   | Volume  |
|----------|---------|---------|---------|
| joy      | +15%    | +10%    | +5%     |
| surprise | +30%    | +25%    | +15%    |
| neutral  | 0%      | 0%      | 0%      |
| sadness  | -20%    | -15%    | -10%    |
| anger    | +20%    | +15%    | +20%    |
| fear     | +10%    | +5%     | -5%     |
| disgust  | -10%    | -5%     | +5%     |

---

## Installation & Setup (VS Code)

### 1. Extract the zip and open the folder

```
File → Open Folder → empathy-engine
```

### 2. Open the terminal

```
Ctrl+`
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate it

Windows:
```bash
venv\Scripts\activate
```

Mac / Linux:
```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

> First run downloads the HuggingFace emotion model (~300 MB) automatically.

### 6. (Optional) Enable Coqui TTS for higher quality audio

Coqui TTS is free and open-source. To enable it:

```bash
pip install TTS==0.22.0
```

Also install FFmpeg for pitch/rate effects:

- **Windows**: Download from https://ffmpeg.org/download.html, add `bin/` to your PATH
- **Mac**: `brew install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`

### 7. Run the server

```bash
uvicorn app.main:app --reload
```

### 8. Open in browser

```
http://localhost:8000
```

---

## API Reference

### POST /generate

Request:
```json
{ "text": "This is the BEST news ever!!!", "voice_type": "default" }
```

Response:
```json
{
  "emotion": "excited",
  "confidence": 0.94,
  "intensity": 0.91,
  "audio_url": "/static/audio/abc123.wav",
  "voice_params": { "pitch_pct": 22.75, "rate_pct": 27.3, "volume_pct": 13.65 },
  "all_emotions": { "joy": 0.94, "neutral": 0.03, ... },
  "tts_engine": "coqui"
}
```

### GET /history

Returns last 20 generation entries.

### GET /health

Returns TTS engine availability:
```json
{ "status": "ok", "coqui_available": true }
```

---

## Folder Structure

```
empathy-engine/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── emotion_detector.py
│   ├── intensity.py
│   ├── emotion_mapper.py
│   ├── tts_service.py
│   ├── models.py
│   └── main.py
├── static/
│   └── audio/
├── templates/
│   └── index.html
├── requirements.txt
├── README.md
└── .env
```

---

## Future Improvements

- Streaming TTS playback via WebSocket
- Multi-language emotion models
- Voice cloning via Coqui XTTS
- User accounts + persistent history database
- Batch text processing
=======
# Empathy-Engine
>>>>>>> 5972eac470a414f35e0bfaac90d268da7f0e3874
