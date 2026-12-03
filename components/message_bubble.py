"""
Message Bubble Component
========================
Renders individual user and AI messages with distinct styling.
"""

import streamlit as st


def render_message(role: str, content: str) -> None:
    """
    Renders a single chat message bubble.
    
    Args:
        role: 'user' or 'assistant'
        content: The text of the message
    """
    if role == "user":
        # User messages aligned to the right
        _, right_col = st.columns([1, 4])
        with right_col:
            st.markdown(
                f"""
                <div class="chat-bubble user-bubble">
                    {content}
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        # Assistant messages aligned to the left
        left_col, _ = st.columns([4, 1])
        with left_col:
            st.markdown(
                f"""
                <div class="chat-bubble assistant-bubble">
                    {content}
                </div>
                """,
                unsafe_allow_html=True,
            )