from groq import Groq
from google import genai
from openai import OpenAI
from utils.config import GROQ_API_KEY, GEMINI_API_KEY
import streamlit as st

# Groq client
@st.cache_resource
def get_groq_client():
    if not GROQ_API_KEY:
        st.error("GROQ_API_KEY not found in .env")
        return None
    return Groq(api_key=GROQ_API_KEY)

# Gemini configuration (Supports Google SDK and OpenRouter)
@st.cache_resource
def get_gemini_client():
    if not GEMINI_API_KEY:
        st.error("GEMINI_API_KEY not found in .env")
        return None
    
    # Check if it's an OpenRouter key
    if GEMINI_API_KEY.startswith("sk-or-v1-"):
        return OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=GEMINI_API_KEY,
        )
    
    return genai.Client(api_key=GEMINI_API_KEY)

groq_client = get_groq_client()
gemini_client = get_gemini_client()