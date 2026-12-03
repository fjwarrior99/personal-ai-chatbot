# ✨ Nova — Personal AI Chatbot

Nova is a premium, context-aware AI assistant built with Python and Streamlit. It features a futuristic dark-themed UI, real-time typing indicators, and seamless multi-provider AI fallback (Groq + Google Gemini).

## 🚀 Features
- **Modern UI/UX**: Dark navy theme with electric blue accents, custom CSS, and smooth animations.
- **Context Retention**: Nova remembers your previous messages within the same conversation.
- **Conversation Management**: Create new chats, view history, and clear current chats.
- **Dual AI Providers**: Uses Groq (Llama 3) as primary and Google Gemini as a fallback for maximum reliability.
- **Responsive**: Works on desktop and mobile.

## 🛠️ Tech Stack
- **Frontend**: Streamlit, Custom CSS
- **Backend**: Python
- **AI**: Groq API, Google Gemini API
- **Deployment**: Streamlit Community Cloud

## ⚙️ Local Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/personal-ai-chatbot.git
   cd personal-ai-chatbot
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   ```
   **Windows:**
   ```bash
   .\.venv\Scripts\Activate.ps1
   ```
   **macOS/Linux:**
   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the root directory based on `.env.example` and add your API keys:
   ```env
   GROQ_API_KEY=your_groq_key_here
   GROQ_MODEL=openai/gpt-oss-120b
   GEMINI_API_KEY=your_gemini_key_here
   GEMINI_MODEL=gemini-3.6-flash
   ```

5. Run the app:
   ```bash
   streamlit run app.py
   ```

## 📁 Project Structure
```text
personal-ai-chatbot/
│
├── app.py                     # Main entry point
├── requirements.txt           # Dependencies
├── README.md                  # Documentation
├── .gitignore                 # Git ignore rules
├── .env.example               # Environment variable template
├── .env                       # Real API keys (ignored by Git)
│
├── config/                    # Configuration files
├── services/
│   └── ai_service.py          # AI provider logic (Groq + Gemini)
├── components/
│   ├── sidebar.py             # Sidebar UI
│   ├── chat_interface.py      # Main chat UI
│   └── message_bubble.py      # Message rendering
├── utils/
│   └── helpers.py             # Utility functions
└── assets/
    ├── styles.css             # Custom CSS theme
    └── images/                # Logo and icons
```

## 📄 License
This project is open-source and available under the MIT License.
```