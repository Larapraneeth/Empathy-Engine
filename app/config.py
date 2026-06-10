import os
from dotenv import load_dotenv

load_dotenv()

EMOTION_MODEL = "j-hartmann/emotion-english-distilroberta-base"
AUDIO_OUTPUT_DIR = "static/audio"

EMOTION_VOICE_MAP = {
    "joy": {
        "rate_modifier": 0.15,
        "pitch_modifier": 0.10,
        "volume_modifier": 0.05,
        "label": "happy"
    },
    "surprise": {
        "rate_modifier": 0.30,
        "pitch_modifier": 0.25,
        "volume_modifier": 0.15,
        "label": "excited"
    },
    "neutral": {
        "rate_modifier": 0.0,
        "pitch_modifier": 0.0,
        "volume_modifier": 0.0,
        "label": "neutral"
    },
    "sadness": {
        "rate_modifier": -0.20,
        "pitch_modifier": -0.15,
        "volume_modifier": -0.10,
        "label": "sad"
    },
    "anger": {
        "rate_modifier": 0.20,
        "pitch_modifier": 0.15,
        "volume_modifier": 0.20,
        "label": "angry"
    },
    "fear": {
        "rate_modifier": 0.10,
        "pitch_modifier": 0.05,
        "volume_modifier": -0.05,
        "label": "concerned"
    },
    "disgust": {
        "rate_modifier": -0.10,
        "pitch_modifier": -0.05,
        "volume_modifier": 0.05,
        "label": "disgusted"
    }
}

BASE_RATE_WPM = 150
BASE_PITCH_HZ = 100.0
BASE_VOLUME = 1.0
