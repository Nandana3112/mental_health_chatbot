from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import get_llm_response
from app.sentiment import analyze_sentiment, apply_safeguards

app = FastAPI()

class ChatRequest(BaseModel):
    history: list

class ChatResponse(BaseModel):
    bot_reply: str
    sentiment_label: str
    sentiment_score: float
    risk_level: str
    flagged: bool

CRISIS_TEMPLATE = "If you are in crisis or need immediate support, please reach out to a trusted person or professional."
MONITOR_APPEND = "\nI'm here to listen. Would you like to share more, or explore some ways to manage stress together?"
ELEVATED_APPEND = "\nIt might help to talk through what's bothering you. Would you like some tips on coping or relaxation?"

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # Get the latest user message for sentiment and safeguards
    user_message = ""
    # Find the last user message in history
    for msg in reversed(request.history):
        if msg["role"] == "user":
            user_message = msg["content"]
            break

    sentiment = analyze_sentiment(user_message)
    safeguard = apply_safeguards(user_message, sentiment)
    risk_level = safeguard["risk_level"]
    flagged = safeguard["flagged"]

    base_reply = get_llm_response(request.history)

    # Only show fallback if LM Studio failed
    if risk_level == "crisis":
        bot_reply = CRISIS_TEMPLATE
    elif base_reply.startswith("I'm sorry, I couldn't generate"):
        bot_reply = "I’m here to listen. Would you like to share more, or explore some ways to manage stress together?"
    elif risk_level == "monitor":
        bot_reply = base_reply + MONITOR_APPEND
    elif risk_level == "elevated":
        bot_reply = base_reply + ELEVATED_APPEND
    else:
        bot_reply = base_reply

    return ChatResponse(
        bot_reply=bot_reply,
        sentiment_label=sentiment["label"],
        sentiment_score=sentiment["score"],
        risk_level=risk_level,
        flagged=flagged
    )