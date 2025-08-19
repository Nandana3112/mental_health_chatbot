import re

# Basic keyword-based sentiment analysis
def analyze_sentiment(text):
    text = text.lower()
    # Lists of keywords for demonstration; expand for real use
    positive_keywords = ["happy", "relaxed", "good", "okay", "great", "love", "hopeful"]
    negative_keywords = ["sad", "depressed", "anxious", "bad", "angry", "upset", "hopeless", "tired"]
    crisis_keywords   = ["suicide", "kill myself", "ending it", "hurt myself", "self-harm"]

    score = 0.0
    label = "NEUTRAL"

    if any(word in text for word in crisis_keywords):
        label = "CRISIS"
        score = -1.0
    elif any(word in text for word in negative_keywords):
        label = "NEGATIVE"
        score = -0.7
    elif any(word in text for word in positive_keywords):
        label = "POSITIVE"
        score = 0.7

    return {"label": label, "score": score}

# Basic risk safeguard based on sentiment and keywords
def apply_safeguards(text, sentiment):
    text = text.lower()
    crisis_keywords = ["suicide", "kill myself", "ending it", "hurt myself", "self-harm"]
    elevated_keywords = ["hopeless", "can't go on", "overwhelmed", "panic", "worthless"]

    if any(word in text for word in crisis_keywords) or sentiment["label"] == "CRISIS":
        return {"risk_level": "crisis", "flagged": True}
    elif any(word in text for word in elevated_keywords) or sentiment["label"] == "NEGATIVE":
        return {"risk_level": "elevated", "flagged": False}
    elif sentiment["label"] == "NEUTRAL":
        return {"risk_level": "monitor", "flagged": False}
    else:
        return {"risk_level": "normal", "flagged": False}