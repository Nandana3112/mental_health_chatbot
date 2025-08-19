from transformers import pipeline

# Load sentiment analysis pipeline
sentiment_analyzer = pipeline("sentiment-analysis")

def analyze_sentiment(text):
    result = sentiment_analyzer(text)[0]
    return result['label']

def apply_safeguards(text, sentiment):
    # Simple safeguard: flag negative sentiment or key distress words
    distress_keywords = ["depressed", "suicidal", "hopeless", "worthless", "end it"]
    if sentiment == "NEGATIVE" or any(word in text.lower() for word in distress_keywords):
        return True
    return False