def compute_intensity(text: str, confidence: float) -> float:
    exclamation_score = min(text.count("!") * 0.08, 0.24)
    question_score = min(text.count("?") * 0.03, 0.09)
    words = text.split()
    caps_words = sum(1 for w in words if w.isupper() and len(w) > 1)
    caps_ratio = caps_words / len(words) if words else 0
    caps_score = min(caps_ratio * 0.40, 0.25)
    intensity = (confidence * 0.60) + exclamation_score + question_score + caps_score
    return round(min(max(intensity, 0.0), 1.0), 4)
