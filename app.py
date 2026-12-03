"""
Personal AI Chatbot — Main Entry Point
=======================================
This is the Streamlit application entry point.
"""

import streamlit as st
from components.sidebar import render_sidebar
from components.chat_interface import render_chat_interface
from services.ai_service import AIService

# --------------------------------------------------------------
# 1. Page configuration (MUST be first Streamlit command)
# --------------------------------------------------------------
st.set_page_config(
    page_title="Nova — Personal AI Chatbot",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------
# 2. Load custom CSS theme
# --------------------------------------------------------------
def load_css(path: str = "assets/styles.css") -> None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            css = f.read()
        if css.strip():
            st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_css()

# --------------------------------------------------------------
# 3. Initialize Session State
# --------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None
    
if "history" not in st.session_state:
    st.session_state.history = []  

# Initialize the AI Service only once per session
if "ai_service" not in st.session_state:
    st.session_state.ai_service = AIService()

# --------------------------------------------------------------
# 4. Render Sidebar
# --------------------------------------------------------------
render_sidebar()

# --------------------------------------------------------------
# 5. Render Main Chat Area
# --------------------------------------------------------------
render_chat_interface()