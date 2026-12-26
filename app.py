import asyncio
import os
import tempfile

import edge_tts
import streamlit as st
from faster_whisper import WhisperModel

from agent import answer, create_ticket

st.set_page_config(page_title="HR / IT Helpdesk", page_icon="🧭")
st.title("HR / IT Helpdesk")
st.caption("Policy answers include their source file and section. Voice and text use the same agent.")

question = st.chat_input("Ask an HR or IT question")
audio = st.audio_input("Or record a question", sample_rate=16000)
if audio:
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        f.write(audio.getvalue())
        audio_path = f.name
    try:
        model = WhisperModel(os.getenv("WHISPER_MODEL", "base"), device="cpu", compute_type="int8")
        segments, _ = model.transcribe(audio_path, vad_filter=True)
        question = " ".join(segment.text.strip() for segment in segments).strip()
        if question:
            st.write(f"Heard: {question}")
    finally:
        os.unlink(audio_path)

if question:
    with st.spinner("Checking the policy documents and approved employee data..."):
        response = answer(question)
    st.markdown(response)
    async def speak(text):
        out = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
        out.close()
        await edge_tts.Communicate(text, os.getenv("TTS_VOICE", "en-US-AriaNeural")).save(out.name)
        return out.name
    try:
        path = asyncio.run(speak(response))
        st.audio(path, format="audio/mp3")
        os.unlink(path)
    except Exception as exc:
        st.caption(f"Speech playback unavailable: {type(exc).__name__}")

with st.expander("Create a mock IT ticket"):
    summary = st.text_input("Short issue summary", key="ticket_summary")
    if st.button("Create demo ticket") and summary.strip():
        st.success(create_ticket(summary))
