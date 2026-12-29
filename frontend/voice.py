"""Speech to text for the chatbot. Runs locally, so recordings are not uploaded."""
import io

import streamlit as st
from faster_whisper import WhisperModel

MODEL_SIZE = "base"  # "tiny" is faster, "small" is more accurate


@st.cache_resource(show_spinner="Loading speech model (first time only)...")
def load_model():
    return WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")


def transcribe(audio_bytes: bytes) -> str:
    """Return the spoken text, or an empty string if no speech was found."""
    segments, _ = load_model().transcribe(io.BytesIO(audio_bytes), vad_filter=True)
    return " ".join(segment.text.strip() for segment in segments).strip()
