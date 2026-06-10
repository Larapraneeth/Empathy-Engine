from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime
from app.models import GenerateRequest, GenerateResponse, VoiceParams, HistoryEntry
from app.emotion_detector import detect_emotion
from app.intensity import compute_intensity
from app.emotion_mapper import map_emotion_to_voice
from app.tts_service import generate_audio

app = FastAPI(title="Empathy Engine")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

history: list[HistoryEntry] = []

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate", response_model=GenerateResponse)
async def generate(req: GenerateRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    detected = detect_emotion(req.text)
    emotion = detected["emotion"]
    confidence = detected["confidence"]
    all_emotions = detected["all_emotions"]
    intensity = compute_intensity(req.text, confidence)
    voice_data = map_emotion_to_voice(emotion, intensity)
    audio_url, tts_engine = generate_audio(
        req.text,
        req.voice_type,
        voice_data["rate_pct"],
        voice_data["pitch_pct"],
        voice_data["volume_pct"]
    )
    entry = HistoryEntry(
        text=req.text,
        emotion=voice_data["label"],
        confidence=confidence,
        intensity=intensity,
        audio_url=audio_url,
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        tts_engine=tts_engine
    )
    history.insert(0, entry)
    if len(history) > 20:
        history.pop()
    return GenerateResponse(
        emotion=voice_data["label"],
        confidence=confidence,
        intensity=intensity,
        audio_url=audio_url,
        voice_params=VoiceParams(
            pitch_pct=voice_data["pitch_pct"],
            rate_pct=voice_data["rate_pct"],
            volume_pct=voice_data["volume_pct"]
        ),
        all_emotions=all_emotions,
        tts_engine=tts_engine
    )

@app.get("/history")
async def get_history():
    return history

@app.get("/health")
async def health():
    from app.tts_service import COQUI_AVAILABLE
    return {"status": "ok", "coqui_available": COQUI_AVAILABLE}
