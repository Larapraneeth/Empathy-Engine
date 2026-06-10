from app.config import EMOTION_VOICE_MAP

def map_emotion_to_voice(emotion: str, intensity: float) -> dict:
    mapping = EMOTION_VOICE_MAP.get(emotion, EMOTION_VOICE_MAP["neutral"])
    pitch_pct = round(mapping["pitch_modifier"] * intensity * 100, 2)
    rate_pct = round(mapping["rate_modifier"] * intensity * 100, 2)
    volume_pct = round(mapping["volume_modifier"] * intensity * 100, 2)
    return {
        "label": mapping["label"],
        "pitch_pct": pitch_pct,
        "rate_pct": rate_pct,
        "volume_pct": volume_pct
    }
