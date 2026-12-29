import streamlit as st
import requests
import tempfile
from gtts import gTTS
import time

from voice import transcribe

# ------- Custom CSS for improved alignment, bubbles, and readability -------
st.markdown("""
    <style>
    body, .stApp {
        background: linear-gradient(135deg, #ecf2ff 0%, #e3eafc 100%);
        background-attachment: fixed;
    }
    .chat-container {
        max-width: 650px;
        margin: 0 auto;
        padding-top: 24px;
    }
    .title-anim {
        font-size: 2.4em;
        font-weight: bold;
        text-align: center;
        margin-top: 16px;
        margin-bottom: 4px;
        animation: colorpulse 3s infinite;
        background: -webkit-linear-gradient(#7c83fd, #b6f0ff 80%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 1px;
    }
    @keyframes colorpulse {
        0% { color: #b6f0ff; }
        50% { color: #7c83fd; }
        100% { color: #ecf2ff; }
    }
    .input-label {
        color: #232946;
        font-size: 1.07em;
        font-weight: 600;
        margin-bottom: 2px;
        margin-top: 18px;
        display: block;
        text-align: left;
    }
    .bubble-user {
        background: linear-gradient(90deg, #b6d0ff 60%, #e0e7ff 100%);
        border-radius: 16px 16px 0 16px;
        padding: 12px 18px;
        font-size: 1.13em;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        color: #232946;
        font-weight: 500;
        max-width: 90%;
        word-break: break-word;
        white-space: pre-wrap;
        box-shadow: 0 2px 8px #b0b8fa33;
        margin-left: 0;
    }
    .bubble-bot {
        background: linear-gradient(90deg, #fff6e5 60%, #faf6f0 100%);
        border-radius: 16px 16px 16px 0;
        padding: 14px 22px;
        font-size: 1.13em;
        margin-bottom: 8px;
        display: flex;
        align-items: flex-start;
        color: #5d463d;
        font-weight: 500;
        max-width: 90%;
        word-break: break-word;
        white-space: pre-wrap;
        box-shadow: 0 2px 8px #fae1b033;
        margin-right: 0;
    }
    .avatar {
        font-size: 1.6em;
        margin-right: 10px;
        margin-left: 2px;
        vertical-align: middle;
        flex-shrink: 0;
        align-self: flex-start;
    }
    .meta {
        font-size: 1em;
        color: #6a7a8c;
        margin-left: 10px;
        margin-bottom: 10px;
        font-weight: 400;
        text-align: left;
        margin-top: 0;
    }
    .typing {
        font-size: 1em;
        color: #7c83fd;
        font-style: italic;
        animation: blink 1.2s infinite;
        margin-left: 10px;
        text-align: left;
    }
    @keyframes blink {
        0% { opacity: 0.7;}
        50% { opacity: 1;}
        100% { opacity: 0.7;}
    }
    .stTextInput > div > input {
        background: #f8fafc !important;
        color: #232946 !important;
        border-radius: 12px !important;
        border: 1px solid #b6d0ff !important;
        font-size: 1.09em !important;
    }
    .stButton > button {
        background: #7c83fd !important;
        color: #fff !important;
        border-radius: 12px !important;
        border: none !important;
        font-weight: 600 !important;
        font-size: 1em !important;
        padding: 8px 20px;
        margin-top: 4px;
        margin-bottom: 10px;
        transition: background 0.2s;
    }
    .stButton > button:active, .stButton > button:hover {
        background: #b6f0ff !important;
        color: #232946 !important;
    }
    .audio-tip {
        color: #6a7a8c !important;
        font-size: 0.98em;
        margin-bottom: 5px;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title-anim">🧠 Mental Health Chatbot</div>', unsafe_allow_html=True)
st.write("")
st.markdown("""
<div style="text-align:center; font-size: 1.2em; color: #232946; margin-bottom: 8px;">
    Welcome! This chatbot offers supportive, non-clinical conversation. Your privacy is respected. 
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="chat-container">', unsafe_allow_html=True)

# Session state for chat history and input
if "history" not in st.session_state:
    st.session_state.history = []
if "audio_enabled" not in st.session_state:
    st.session_state.audio_enabled = True
if "input_message" not in st.session_state:
    st.session_state.input_message = ""

# A new key after each message resets the text box and the recorder
if "input_key_counter" not in st.session_state:
    st.session_state.input_key_counter = 0
if "last_recording" not in st.session_state:
    st.session_state.last_recording = None
input_key = f"input_message_{st.session_state.input_key_counter}"

# -------- Voice input (microphone) --------
st.markdown('<span class="input-label">🎤 Voice Input:</span>', unsafe_allow_html=True)
recording = st.audio_input(
    "Record your message",
    key=f"recording_{st.session_state.input_key_counter}",
    label_visibility="collapsed"
)

# Turn each new recording into text once and put it in the message box
if recording is not None and recording.file_id != st.session_state.last_recording:
    st.session_state.last_recording = recording.file_id
    try:
        with st.spinner("Turning your voice into text..."):
            spoken_text = transcribe(recording.getvalue())
        if spoken_text:
            st.session_state[input_key] = spoken_text
        else:
            st.warning("I couldn't hear any speech. Please try again or type your message.")
    except Exception as e:
        print("Voice input error:", e)
        st.error("Voice input isn't working right now. Please type your message.")

def animated_typing(text, delay=0.015):
    bot_area = st.empty()
    curr = ""
    for c in text:
        curr += c
        bot_area.markdown(
            f'<div class="bubble-bot"><span class="avatar">🤖</span><span style="flex:1;">{curr}</span></div>',
            unsafe_allow_html=True
        )
        time.sleep(delay)
    bot_area.markdown(
        f'<div class="bubble-bot"><span class="avatar">🤖</span><span style="flex:1;">{curr}</span></div>',
        unsafe_allow_html=True
    )

# Show chat history
for i, turn in enumerate(st.session_state.history):
    st.markdown(
        f'<div class="bubble-user"><span class="avatar">🧑‍💼</span><span style="flex:1;">{turn["user"]}</span></div>',
        unsafe_allow_html=True
    )
    if i == len(st.session_state.history) - 1:
        animated_typing(turn["bot"])
    else:
        st.markdown(
            f'<div class="bubble-bot"><span class="avatar">🤖</span><span style="flex:1;">{turn["bot"]}</span></div>',
            unsafe_allow_html=True
        )
    meta = f'<span class="meta">Sentiment: {turn["sentiment"]} | Risk: {turn["risk"]}'
    if turn["flagged"]:
        meta += " | ⚠️ Flagged"
    meta += "</span>"
    st.markdown(meta, unsafe_allow_html=True)
    st.write("---")

# Always show input box
st.markdown('<span class="input-label">You:</span>', unsafe_allow_html=True)

user_message = st.text_input(
    "Type your message",
    key=input_key,
    label_visibility="collapsed"
)

send_col, audio_col = st.columns([4, 1])
send_clicked = send_col.button("Send", use_container_width=True)
audio_enable_clicked = audio_col.button("🔊" if st.session_state.audio_enabled else "🔇", use_container_width=True)

if audio_enable_clicked:
    st.session_state.audio_enabled = not st.session_state.audio_enabled

if send_clicked and user_message.strip():
    st.markdown('<div class="typing">🤖 Bot is typing...</div>', unsafe_allow_html=True)
    history = [{"role": "system", "content": "You are a supportive chatbot for mental health."}]
    for turn in st.session_state.history:
        history.append({"role": "user", "content": turn["user"]})
        history.append({"role": "assistant", "content": turn["bot"]})
    history.append({"role": "user", "content": user_message})
    try:
        response = requests.post("http://127.0.0.1:8000/chat", json={"history": history}, timeout=40)
        data = response.json()
        st.session_state.history.append({
            "user": user_message,
            "bot": data["bot_reply"],
            "sentiment": f'{data.get("sentiment_label","?")} ({data.get("sentiment_score",0):.2f})',
            "risk": data.get("risk_level","?"),
            "flagged": data.get("flagged", False)
        })
        st.session_state.input_key_counter += 1  # Increment key to reset input box
        st.rerun()
    except Exception as e:
        st.session_state.history.append({
            "user": user_message,
            "bot": "Sorry, there was an error connecting to the backend.",
            "sentiment": "?",
            "risk": "?",
            "flagged": False
        })
        st.session_state.input_key_counter += 1  # Increment key to reset input box
        st.rerun()

# Audio for bot reply
if st.session_state.audio_enabled and st.session_state.history:
    last_bot = st.session_state.history[-1]["bot"]
    if last_bot:
        tts = gTTS(text=last_bot, lang="en")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            tts.save(fp.name)
            st.audio(fp.name, format="audio/mp3")

st.markdown("""
    <hr>
    <div class="audio-tip" style="text-align:center;">
        <b>💡 Tip:</b> Try sharing how you feel or ask for coping strategies, relaxation, or grounding exercises.<br>
        <b>🎤</b> Record your message, check the text, then press Send.<br>
        <b>🔊</b> Click speaker to enable/disable bot audio reply.
    </div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)  # Close chat-container