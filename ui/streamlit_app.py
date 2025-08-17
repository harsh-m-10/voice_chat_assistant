# ui/streamlit_app.py

import streamlit as st
from app.chat_manager import ChatManager
from app.llm_engine import query_llm_stream
from app.tts_engine import TextToSpeech
from app.stt_engine import SpeechToText

st.set_page_config(page_title="Jarvis Assistant", layout="wide")
st.title("🎙️ Jarvis - Your Local Voice AI Assistant")

chat = ChatManager()
tts = TextToSpeech()
stt = SpeechToText()

if 'listening' not in st.session_state:
    st.session_state.listening = False
if 'live_user_input' not in st.session_state:
    st.session_state.live_user_input = ""

# Mic input
col1, col2 = st.columns([1, 9])
with col1:
    if st.button("🎤 Talk to Jarvis"):
        st.session_state.listening = True

# Live transcription
if st.session_state.listening:
    placeholder = st.empty()

    def update_transcript(text):
        st.session_state.live_user_input = text
        placeholder.markdown(f"**🧑 You (live):** {text}")

    with st.spinner("Listening..."):
        final_user_text = stt.listen_live(ui_callback=update_transcript)

    if final_user_text.strip():
        chat.add_user_message(final_user_text)
    st.session_state.listening = False
    st.rerun()

# Show chat history
for entry in chat.get_history():
    role = "🧑 You" if entry["role"] == "user" else "🤖 Jarvis"
    st.markdown(f"**{role}:** {entry['content']}")

# Streamed response + speech
if chat.get_history() and chat.get_history()[-1]["role"] == "user":
    placeholder = st.empty()
    spoken_tokens = []

    def update_response(text):
        placeholder.markdown(f"**🤖 Jarvis:** {text}")

    def collect_token(token):
        if token.strip():
            spoken_tokens.append(token.strip())

    with st.spinner("Jarvis is thinking..."):
        final_reply = query_llm_stream(
            chat.get_history(),
            on_token=update_response,
            on_token_stream=collect_token
        )

    chat.add_assistant_message(final_reply)
    tts.speak_streaming(spoken_tokens)
    st.rerun()
