# sentiment.py
def score_sentiment(text: str) -> dict:
    text_lower = text.lower()
    negative_words = ["layoff", "lawsuit", "delayed", "restructuring", "investigation"]
    positive_words = ["funding", "growth", "award", "partnership", "expansion", "profit"]

    score = 0.0
    for word in positive_words:
        if word in text_lower:
            score += 0.3
    for word in negative_words:
        if word in text_lower:
            score -= 0.3

    score = max(-1.0, min(1.0, score))
    label = "positive" if score > 0 else "negative" if score < 0 else "neutral"
    return {"score": round(score, 2), "label": label}