from transformers import pipeline
from app.config import EMOTION_MODEL

_classifier = None

def get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = pipeline(
            "text-classification",
            model=EMOTION_MODEL,
            top_k=None,
            device=-1
        )
    return _classifier

def detect_emotion(text: str) -> dict:
    classifier = get_classifier()
    results = classifier(text)[0]
    sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
    top = sorted_results[0]
    all_emotions = {r["label"]: round(r["score"], 4) for r in sorted_results}
    return {
        "emotion": top["label"],
        "confidence": round(top["score"], 4),
        "all_emotions": all_emotions
    }
