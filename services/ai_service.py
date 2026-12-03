"""
AI Service
==========
Supports Groq (default) and Google Gemini (fallback).
"""

import os
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def get_env_or_secret(key: str, default: str | None = None) -> str | None:
    """Retrieve configuration from Streamlit secrets or .env."""
    try:
        return st.secrets[key]
    except Exception:
        return os.getenv(key, default)


class AIService:
    """Wrapper supporting Groq (primary) and Gemini (fallback)."""

    def __init__(self):
        # --- Groq config (Primary) ---
        self.groq_api_key = get_env_or_secret("GROQ_API_KEY")
        self.groq_model = get_env_or_secret("GROQ_MODEL", "llama-3.3-70b-versatile")
        self.groq_client = None

        # --- Gemini config (Fallback) ---
        self.gemini_api_key = get_env_or_secret("GEMINI_API_KEY")
        self.gemini_model = get_env_or_secret("GEMINI_MODEL", "gemini-3.6-flash")
        self.gemini_client = None

        # Initialize Groq client
        if self.groq_api_key and self.groq_api_key != "your_groq_api_key_here":
            try:
                self.groq_client = Groq(api_key=self.groq_api_key)
            except Exception as e:
                st.warning(f"Groq initialization failed: {e}")

        # Initialize Gemini client (with retry logic)
        if self.gemini_api_key and self.gemini_api_key != "your_api_key_here":
            try:
                retry_options = types.HttpRetryOptions(
                    attempts=3,
                    initial_delay=2.0,
                    max_delay=10.0,
                    http_status_codes=[503, 429],
                )
                self.gemini_client = genai.Client(
                    api_key=self.gemini_api_key,
                    http_options=types.HttpOptions(retry_options=retry_options),
                )
            except Exception as e:
                st.warning(f"Gemini initialization failed: {e}")

    def is_ready(self) -> bool:
        """Return True if at least one provider is configured."""
        return self.groq_client is not None or self.gemini_client is not None

    def _generate_groq(self, history: list[dict], user_message: str) -> str:
        """Generate a response using Groq."""
        messages = []
        for msg in history:
            messages.append({"role": msg["role"], "content": msg["content"]})
        messages.append({"role": "user", "content": user_message})

        response = self.groq_client.chat.completions.create(
            model=self.groq_model,
            messages=messages,
        )
        return response.choices[0].message.content

    def _generate_gemini(self, history: list[dict], user_message: str) -> str:
        """Generate a response using Gemini."""
        contents = []
        for msg in history:
            role = "user" if msg["role"] == "user" else "model"
            contents.append({"role": role, "parts": [{"text": msg["content"]}]})
        contents.append({"role": "user", "parts": [{"text": user_message}]})

        response = self.gemini_client.models.generate_content(
            model=self.gemini_model,
            contents=contents,
        )
        return response.text

    def generate_response(self, history: list[dict], user_message: str) -> str:
        """
        Attempt Groq first. If it fails (network/quota), fallback to Gemini.
        """
        if not self.is_ready():
            return "Error: No AI provider is configured. Please check your API keys."

        # Try Groq first (default provider)
        if self.groq_client is not None:
            try:
                return self._generate_groq(history, user_message)
            except Exception as e:
                # Log to console but don't show on screen (silent fallback)
                print(f"Groq Error: {e}")
                # Fall through to Gemini below

        # Fallback to Gemini
        if self.gemini_client is not None:
            try:
                return self._generate_gemini(history, user_message)
            except Exception as e:
                return f"⚠️ Error: Both Groq and Gemini failed. Last error: {str(e)}"

        return "⚠️ Error: Groq failed and Gemini is not configured."