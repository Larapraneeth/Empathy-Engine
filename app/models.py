from pydantic import BaseModel
from typing import Optional

class GenerateRequest(BaseModel):
    text: str
    voice_type: Optional[str] = "default"

class VoiceParams(BaseModel):
    pitch_pct: float
    rate_pct: float
    volume_pct: float

class GenerateResponse(BaseModel):
    emotion: str
    confidence: float
    intensity: float
    audio_url: str
    voice_params: VoiceParams
    all_emotions: Optional[dict] = None
    tts_engine: Optional[str] = None

class HistoryEntry(BaseModel):
    text: str
    emotion: str
    confidence: float
    intensity: float
    audio_url: str
    timestamp: str
    tts_engine: Optional[str] = None
