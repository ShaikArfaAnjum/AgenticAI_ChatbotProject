import streamlit as st
from chatbot import get_response_stream

st.set_page_config(page_title="Gemini AI", page_icon="✨")

st.markdown("""
<style>
.stApp {
    background: #0B0E17;
    color: white;
}
header, footer {visibility: hidden;}

.block-container {
    max-width: 900px;
    padding: 1.5rem 25px;
    margin: auto;
}

.title {
    text-align: center;
    padding: 18px;
    background: linear-gradient(120deg,#1E3A8A,#5B21B6);
    border-radius: 14px;
    margin-bottom: 18px;
}
.title h2 {font-size: 25px; margin: 0; color: white;}
.title p {font-size: 13px; margin: 5px 0 0; color: #ddd;}

.user {
    background: #3730A3;
    color: white;
    padding: 11px 14px;
    border-radius: 12px;
    margin: 10px 0 10px auto;
    width: fit-content;
    max-width: 85%;
    font-size: 15px;
}
.bot {
    background: #252E40;
    color: white;
    padding: 11px 14px;
    border-radius: 12px;
    margin: 10px 0;
    max-width: 85%;
    font-size: 15px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #151B29;
    border: 1px solid #30394B;
    border-radius: 14px;
}

.stTextInput input {
    background: #151B29;
    color: white;
    border: 1px solid #46516A;
    border-radius: 10px;
    font-size: 15px;
}
.stButton button {
    background: #5145CD;
    color: white;
    border: none;
    border-radius: 10px;
    height: 42px;
}
</style>
""", unsafe_allow_html=True)

# Centered header
st.markdown("""
<div class="title">
<h2>✨ Gemini AI Chatbot</h2>
<p>Your intelligent AI assistant</p>
</div>
""", unsafe_allow_html=True)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Chat box
chat_box = st.container(height=340, border=True)

with chat_box:
    if not st.session_state.messages:
        st.markdown(
            "<p style='text-align:center;color:#A5B4FC;"
            "padding:65px 0;font-size:18px;'>"
            "How can I help you today? ✨</p>",
            unsafe_allow_html=True
        )

    for msg in st.session_state.messages:
        cls = "user" if msg["role"] == "user" else "bot"
        icon = "👤" if cls == "user" else "✨"

        st.markdown(
            f'<div class="{cls}">{icon} {msg["content"]}</div>',
            unsafe_allow_html=True
        )

# Input section
with st.form("chat_form", clear_on_submit=True):
    col1, col2 = st.columns([5, 1])

    with col1:
        prompt = st.text_input(
            "Message",
            placeholder="Type your message...",
            label_visibility="collapsed"
        )

    with col2:
        send = st.form_submit_button("Send", use_container_width=True)

if send and prompt.strip():
    user_text = prompt.strip()
    st.session_state.messages.append({"role": "user", "content": user_text})

    with chat_box:
        with st.spinner("Gemini is thinking..."):
            stream_placeholder = st.empty()
            full_reply = ""
            for chunk in get_response_stream(user_text):
                full_reply += chunk
                stream_placeholder.markdown(
                    f'<div class="bot">✨ {full_reply}</div>',
                    unsafe_allow_html=True
                )

    st.session_state.messages.append({"role": "assistant", "content": full_reply})
    st.rerun()

# New Chat button
if st.button("＋ New Chat"):
    st.session_state.messages = []
    st.rerun()


