"""
Chat Interface Component
========================
Handles the main chat area: welcome screen, message display, and input.
"""

import streamlit as st
from components.message_bubble import render_message


def render_welcome_screen() -> str | None:
    """Renders the welcome screen with suggested prompts."""
    _, center_col, _ = st.columns([1, 2, 1])

    with center_col:
        st.markdown("<div style='height: 10vh;'></div>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="welcome-container">
                <div class="welcome-icon">✨</div>
                <h1 class="welcome-title">Hello, I'm Nova.</h1>
                <p class="welcome-subtitle">Your intelligent, context-aware AI assistant.<br>How can I help you today?</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 3vh;'></div>", unsafe_allow_html=True)
        st.markdown("<p class='prompt-heading'>Suggested Prompts</p>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        clicked_prompt = None

        with col1:
            if st.button("💡 Explain quantum computing simply", use_container_width=True, key="prompt_1"):
                clicked_prompt = "Explain quantum computing simply."
            if st.button("✍️ Write a short sci-fi story", use_container_width=True, key="prompt_3"):
                clicked_prompt = "Write a short sci-fi story."

        with col2:
            if st.button("🧠 Brainstorm project ideas for a beginner", use_container_width=True, key="prompt_2"):
                clicked_prompt = "Brainstorm project ideas for a beginner."
            if st.button("🌍 What is the future of AI?", use_container_width=True, key="prompt_4"):
                clicked_prompt = "What is the future of AI?"

    return clicked_prompt


def render_chat_interface() -> None:
    """Main entry point for the chat area."""
    
    # 1. Check if we need to show the welcome screen or chat history
    if len(st.session_state.messages) == 0:
        clicked = render_welcome_screen()
        if clicked:
            st.session_state.pending_prompt = clicked
            st.rerun()
    else:
        # Display chat messages from history
        for msg in st.session_state.messages:
            render_message(msg["role"], msg["content"])

    # 2. Handle input from the chat box
    user_input = st.chat_input("Message Nova...")

    if st.session_state.get("pending_prompt"):
        user_input = st.session_state.pending_prompt
        st.session_state.pending_prompt = None

    # 3. Process the input
    if user_input:
        # Add user message to state and display it
        st.session_state.messages.append({"role": "user", "content": user_input})
        render_message("user", user_input)

        # Show custom typing indicator
        typing_placeholder = st.empty()
        typing_placeholder.markdown(
            """
            <div class="typing-indicator">
                <span></span><span></span><span></span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Generate AI response
        if st.session_state.ai_service.is_ready():
            response = st.session_state.ai_service.generate_response(
                st.session_state.messages[:-1], 
                user_input
            )
            
            # Clear the typing indicator
            typing_placeholder.empty()

            # Add AI response to state and display it
            st.session_state.messages.append({"role": "assistant", "content": response})
            render_message("assistant", response)
        else:
            typing_placeholder.empty()
            st.error("AI service is not ready. Check your API keys.")