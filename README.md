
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

