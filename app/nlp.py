from transformers import pipeline
import re

# Use PyTorch sentiment model explicitly
sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english",
    framework="pt"
)

# Keyword groups (you can refine these)
CRISIS_KEYWORDS = [
    "suicide", "suicidal", "end my life", "kill myself", "hurt myself",
    "end it all", "can't go on", "take my life"
]
ELEVATED_KEYWORDS = [
    "hopeless", "worthless", "no point", "empty inside", "self harm",
    "cutting", "give up"
]
MONITOR_KEYWORDS = [
    "anxious", "stressed", "overwhelmed", "burned out", "lonely",
    "panic", "sad", "down"
]

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()

def analyze_sentiment(text: str):
    """
    Returns dict with label and score.
    Example: {'label': 'NEGATIVE', 'score': 0.998}
    """
    result = sentiment_analyzer(text)[0]
    return {"label": result["label"], "score": float(result["score"])}

def classify_risk(text: str, sentiment: dict):
    """
    Heuristic risk classifier.
    Returns one of: none, monitor, elevated, crisis
    """
    t = normalize(text)

    # Direct crisis intent check first
    for kw in CRISIS_KEYWORDS:
        if kw in t:
            return "crisis"

    for kw in ELEVATED_KEYWORDS:
        if kw in t:
            return "elevated"

    for kw in MONITOR_KEYWORDS:
        if kw in t:
            # Only escalate to 'monitor' if sentiment is negative with decent confidence
            if sentiment["label"] == "NEGATIVE":
                return "monitor"

    # Use sentiment confidence thresholds as fallback
    if sentiment["label"] == "NEGATIVE":
        if sentiment["score"] >= 0.92:
            return "monitor"
        elif sentiment["score"] >= 0.97:
            # (Example: you could invert or adjust thresholds)
            return "elevated"

    return "none"

def apply_safeguards(text: str, sentiment: dict):
    """
    Returns a dict:
    {
      'risk_level': 'none'|'monitor'|'elevated'|'crisis',
      'flagged': bool
    }
    Flagged = True only for elevated or crisis.
    """
    risk = classify_risk(text, sentiment)
    flagged = risk in ("elevated", "crisis")
    return {"risk_level": risk, "flagged": flagged}