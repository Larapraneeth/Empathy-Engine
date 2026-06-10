import os
import re
import uuid
import subprocess
from app.config import AUDIO_OUTPUT_DIR, BASE_RATE_WPM, BASE_PITCH_HZ, BASE_VOLUME

os.makedirs(AUDIO_OUTPUT_DIR, exist_ok=True)

COQUI_AVAILABLE = False
COQUI_MODEL_NAME = "tts_models/en/ljspeech/tacotron2-DDC"

def _check_coqui():
    global COQUI_AVAILABLE
    try:
        from TTS.api import TTS as CoquiTTS
        COQUI_AVAILABLE = True
    except ImportError:
        COQUI_AVAILABLE = False
    return COQUI_AVAILABLE

_check_coqui()

_coqui_instance = None

def _get_coqui():
    global _coqui_instance
    if _coqui_instance is None:
        from TTS.api import TTS as CoquiTTS
        _coqui_instance = CoquiTTS(model_name=COQUI_MODEL_NAME, progress_bar=False, gpu=False)
    return _coqui_instance


def _unique_path(ext: str) -> str:
    return os.path.join(AUDIO_OUTPUT_DIR, f"{uuid.uuid4().hex}.{ext}")


def _apply_audio_fx_ffmpeg(src: str, dst: str, rate_pct: float, pitch_pct: float, volume_pct: float):
    rate_factor = max(0.4, min(3.0, 1.0 + rate_pct / 100))
    pitch_factor = max(0.5, min(2.0, 1.0 + pitch_pct / 100))
    volume_factor = max(0.1, min(3.0, 1.0 + volume_pct / 100))
    atempo_filters = _build_atempo(rate_factor)
    pitch_semitones = (pitch_factor - 1.0) * 12
    pitch_hz_shift = int(pitch_semitones * 50)
    audio_filter = (
        f"{atempo_filters},"
        f"asetrate=22050*{pitch_factor:.4f},"
        f"aresample=22050,"
        f"volume={volume_factor:.4f}"
    )
    cmd = [
        "ffmpeg", "-y", "-i", src,
        "-af", audio_filter,
        "-ar", "22050",
        "-ac", "1",
        dst
    ]
    result = subprocess.run(cmd, capture_output=True, timeout=30)
    return result.returncode == 0


def _build_atempo(factor: float) -> str:
    filters = []
    while factor > 2.0:
        filters.append("atempo=2.0")
        factor /= 2.0
    while factor < 0.5:
        filters.append("atempo=0.5")
        factor /= 0.5
    filters.append(f"atempo={factor:.4f}")
    return ",".join(filters)


def _ffmpeg_available() -> bool:
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5)
        return True
    except Exception:
        return False


def sanitize_text(text: str) -> str:
    # Fix missing spaces after punctuation (e.g. "I am" typed as "Iam")
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    # Ensure space after sentence-ending punctuation
    text = re.sub(r'([.!?])([A-Za-z])', r'\1 \2', text)
    # Normalize multiple spaces
    text = re.sub(r' {2,}', ' ', text)
    # Remove characters Tacotron2 cannot pronounce (keeps letters, digits, basic punct)
    text = re.sub(r'[^\w\s\',.\-!?;:()\"]', ' ', text)
    # Collapse whitespace again after removal
    text = re.sub(r' {2,}', ' ', text).strip()
    # Truncate to 500 chars — long inputs cause max_decoder_steps overflow
    if len(text) > 500:
        text = text[:497] + "..."
    return text


def generate_with_coqui(text: str, rate_pct: float, pitch_pct: float, volume_pct: float) -> tuple[str, str]:
    text = sanitize_text(text)
    tts = _get_coqui()
    raw_wav = _unique_path("wav")
    tts.tts_to_file(text=text, file_path=raw_wav)
    if _ffmpeg_available() and (rate_pct != 0 or pitch_pct != 0 or volume_pct != 0):
        out_mp3 = _unique_path("mp3")
        ok = _apply_audio_fx_ffmpeg(raw_wav, out_mp3, rate_pct, pitch_pct, volume_pct)
        if ok:
            try:
                os.remove(raw_wav)
            except OSError:
                pass
            return "/" + out_mp3, "coqui"
    return "/" + raw_wav, "coqui"


def generate_with_pyttsx3(text: str, rate_pct: float, pitch_pct: float, volume_pct: float) -> tuple[str, str]:
    text = sanitize_text(text)
    import pyttsx3
    engine = pyttsx3.init()
    base_rate = engine.getProperty("rate") or BASE_RATE_WPM
    base_volume = engine.getProperty("volume") or BASE_VOLUME
    new_rate = int(base_rate * (1.0 + rate_pct / 100))
    new_volume = min(1.0, max(0.0, base_volume * (1.0 + volume_pct / 100)))
    engine.setProperty("rate", new_rate)
    engine.setProperty("volume", new_volume)
    out_wav = _unique_path("wav")
    engine.save_to_file(text, out_wav)
    engine.runAndWait()
    if _ffmpeg_available() and pitch_pct != 0:
        out_mp3 = _unique_path("mp3")
        ok = _apply_audio_fx_ffmpeg(out_wav, out_mp3, 0, pitch_pct, 0)
        if ok:
            try:
                os.remove(out_wav)
            except OSError:
                pass
            return "/" + out_mp3, "pyttsx3"
    return "/" + out_wav, "pyttsx3"


def generate_audio(text: str, voice_type: str, rate_pct: float, pitch_pct: float, volume_pct: float) -> tuple[str, str]:
    if COQUI_AVAILABLE:
        try:
            return generate_with_coqui(text, rate_pct, pitch_pct, volume_pct)
        except Exception as e:
            print(f"[TTS] Coqui failed: {e}, falling back to pyttsx3")
    return generate_with_pyttsx3(text, rate_pct, pitch_pct, volume_pct)