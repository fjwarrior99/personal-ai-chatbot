"""
Sidebar Component
=================
Renders the left sidebar: logo, New Chat button, history, and settings.
"""

import streamlit as st


def render_sidebar() -> None:
    """Renders the entire sidebar layout."""
    with st.sidebar:
        # 1. Logo and Brand
        st.markdown(
            """
            <div class="sidebar-brand">
                <span class="brand-icon">✨</span>
                <span class="brand-name">Nova</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # 2. New Chat Button
        if st.button("➕  New Chat", use_container_width=True, key="sidebar_new_chat"):
            # Save current chat to history (if it has messages)
            if len(st.session_state.messages) > 0:
                # Get the first user message as the title
                title = st.session_state.messages[0]["content"][:30] + "..."
                st.session_state.history.append({
                    "title": title,
                    "messages": list(st.session_state.messages)
                })
            
            # Clear the current chat
            st.session_state.messages = []
            st.session_state.pending_prompt = None
            st.rerun()

        st.markdown("<div style='margin-bottom: 1rem;'></div>", unsafe_allow_html=True)

        # 3. Conversation History
        st.markdown("<p class='sidebar-heading'>Recent Chats</p>", unsafe_allow_html=True)
        
        if not st.session_state.history:
            st.caption("No past conversations yet.")
        else:
            for i, chat in enumerate(reversed(st.session_state.history)):
                # Clicking a history item loads that chat
                if st.button(f"💬 {chat['title']}", key=f"history_{i}", use_container_width=True):
                    st.session_state.messages = list(chat["messages"])
                    st.session_state.pending_prompt = None
                    st.rerun()

        st.markdown("<div style='flex-grow: 1;'></div>", unsafe_allow_html=True)
        st.divider()

        # 4. Clear Current Chat Button
        if len(st.session_state.messages) > 0:
            if st.button("🗑️ Clear Current Chat", use_container_width=True, type="primary"):
                st.session_state.messages = []
                st.rerun()

        st.markdown("<div style='margin-bottom: 1rem;'></div>", unsafe_allow_html=True)

        # 5. Settings & About
        with st.expander("⚙️  Settings", expanded=False):
            st.selectbox(
                "Response Style",
                ["Professional", "Casual", "Friendly"],
                key="response_style",
            )
            st.caption("More settings coming soon.")

        with st.expander("ℹ️  About", expanded=False):
            st.markdown(
                """
                **Nova** is a personal AI assistant built with Streamlit, Groq, and Google Gemini. 
                It maintains conversation context and offers a premium chat experience.
                
                *Version 1.0.0*
                """
            )