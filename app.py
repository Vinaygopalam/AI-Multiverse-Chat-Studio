import os
from dotenv import load_dotenv
import streamlit as st
import google.generativeai as genai

from personalities import PERSONAS
from prompts import build_prompt

# MUST be the first Streamlit command
st.set_page_config(
    page_title="AI Multiverse Chat Studio",
    page_icon="🤖",
    layout="wide"
)

# Load CSS
try:
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except:
    pass

# Load API
load_dotenv()
api_key = os.getenv("API_KEY")

if not api_key:
    st.error("API Key not found!")
    st.stop()

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-3.5-flash")

# Sidebar
selected_persona = st.sidebar.selectbox(
    "Choose AI Personality",
    list(PERSONAS.keys())
)

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Title
st.title("🤖 AI Multiverse Chat Studio")
st.write("Choose your AI personality and start chatting!")

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
user_message = st.chat_input("Say something...")

if user_message:

    with st.chat_message("user"):
        st.markdown(user_message)

    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    prompt = build_prompt(
        PERSONAS[selected_persona],
        st.session_state.messages
    )

    try:
        response = model.generate_content(prompt)
        ai_reply = response.text

    except Exception as e:
        ai_reply = str(e)

    with st.chat_message("assistant"):
        st.markdown(ai_reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": ai_reply}
    )