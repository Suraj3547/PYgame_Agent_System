# 🛠️ Installation Guide - PyGame Agent System

Follow this guide to set up your environment and get the AI Game Generator running on your local machine.

## 1. Prerequisites
Ensure you have the following installed:
- **Python 3.10 or higher**: [Download here](https://www.python.org/downloads/)
- **Git**: [Download here](https://git-scm.com/downloads)

## 2. Clone the Project
Open your terminal or command prompt and run:
```bash
git clone <repository-url>
cd pygame-agent-system
```

## 3. Set Up a Virtual Environment (Recommended)
This keeps your project dependencies isolated.
```bash
# Create the environment
python -m venv .venv

# Activate it (Windows)
.venv\Scripts\activate

# Activate it (macOS/Linux)
source .venv/bin/activate
```

## 4. Install Dependencies
Install all required libraries using pip:
```bash
pip install -r requirements.txt
```

## 5. Configure API Keys
The system requires two API keys to function.

1. Create a file named `.env` in the root directory (if it doesn't exist).
2. Add your keys in the following format:
   ```env
   GROQ_API_KEY=your_groq_key_here
   GEMINI_API_KEY=your_gemini_key_here
   ```

### 🗝️ Where to get your keys:
- **Groq API Key**: Get it for free at [Groq Cloud Console](https://console.groq.com/keys).
- **Gemini API Key**: Get it at [Google AI Studio](https://aistudio.google.com/app/apikey).
  > **Note**: Ensure your Gemini key has access to the `gemini-2.0-flash` model.

## 6. Run the Application
Start the Streamlit dashboard:
```bash
streamlit run ui/app.py
```
The application will open automatically in your default web browser at `http://localhost:8501`.

## ❓ Troubleshooting
- **404 Model Not Found**: If you see a 404 error regarding Gemini, ensure your API key is correct and that the model name in `agents/reviewer.py` matches a model available on your account (e.g., `gemini-2.0-flash`).
- **PyGame Errors**: If the generated game fails to run, ensure you have a display/monitor attached, as PyGame requires a GUI environment.
