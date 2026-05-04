# 🎮 PyGame Agent System

An advanced agentic AI framework designed to generate, review, and optimize PyGame applications using a multi-agent orchestration pattern. Powered by **Groq (Llama 3.3)** and **Google Gemini 2.0**.

## 🚀 Overview

This system leverages a specialized team of AI agents to transform a simple text prompt into a fully functional, bug-free PyGame game. The system uses a **Plan-Generate-Review-Fix** pipeline to ensure high-quality, runnable code.

### The Agent Team:
- **Navigator**: Plans the game architecture, mechanics, and logic flow.
- **Generator**: Translates architectural plans into initial PyGame code.
- **Reviewer (Gemini 2.0)**: Performs deep analysis for syntax errors, logic flaws, and missing imports.
- **Improver**: Orchestrates the feedback loop, ensuring code is iteratively refined based on reviewer feedback.

## ✨ Key Features
- **Multi-Agent Orchestration**: Specialized agents for planning, coding, and quality control.
- **Real-time Status Tracking**: Watch the AI "think" and collaborate via a modern Streamlit interface.
- **Self-Healing Code**: The system automatically detects and fixes its own bugs before presenting the final result.
- **Premium UI**: Custom-designed dark mode interface with interactive agent status indicators.

## 🛠️ Technology Stack
- **Logic**: Python
- **LLMs**: Groq (Llama 3.3 70B) & Google Gemini 2.0 Flash
- **SDKs**: `google-genai` (Latest), `groq`
- **UI**: Streamlit
- **Game Engine**: PyGame

## 📋 Prerequisites
- Python 3.10+
- Groq API Key
- Gemini API Key (with access to Gemini 2.0 models)

## ⚙️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd pygame-agent-system
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Update your `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## 🖥️ Usage

Start the premium Streamlit dashboard:

```bash
streamlit run ui/app.py
```

1. Enter your game idea (e.g., "A neon-themed endless runner where you dodge triangles").
2. Watch the agents plan and review in real-time.
3. Download the final, optimized Python code and run it instantly!

## 📂 Project Structure

```text
├── agents/            # Multi-agent logic (Navigator, Reviewer, etc.)
├── ui/                # Premium Streamlit web interface
├── utils/             # LLM client handlers and config
├── requirements.txt   # Project dependencies
└── .env               # API keys
```

## 🛡️ License
MIT License - Feel free to use and modify for your own projects!
