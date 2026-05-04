import sys
import os

# Add parent directory to path to allow imports from agents/utils
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from agents.improver import improve_code

# --- Page Config ---
st.set_page_config(
    page_title="Agentic PyGame Generator",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Premium Look ---
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background: linear-gradient(45deg, #FF4B2B, #FF416C);
        color: white;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(255, 75, 43, 0.4);
    }
    .title-text {
        font-size: 3rem;
        font-weight: 800;
        background: -webkit-linear-gradient(#eee, #333);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .subtitle-text {
        color: #888;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    div.stCode {
        border-radius: 15px;
    }
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/681/681392.png", width=100)
    st.markdown("# System Settings")
    st.divider()
    model_choice = st.selectbox("Primary Agent Model", ["Llama 3.3 70B (Groq)", "Llama 3 8B (Groq)"])
    temp = st.slider("Creativity Level", 0.0, 1.0, 0.7)
    st.info("The reviewer agent always uses Gemini 1.5 Flash for high-accuracy logic checks.")

# --- Main UI ---
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<p class="title-text">🎮 Agentic PyGame</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle-text">Multi-agent orchestration for instant game development</p>', unsafe_allow_html=True)
    
    prompt = st.text_area("What kind of game should we build today?", 
                         placeholder="e.g. A neon-themed endless runner where you dodge triangles...",
                         height=150)
    
    generate_btn = st.button("🚀 IGNITE GENERATION")

with col2:
    st.markdown("### 🤖 Agent Status")
    status_placeholder = st.empty()
    status_placeholder.info("System idle. Waiting for prompt...")

# --- Execution ---
if generate_btn:
    if not prompt.strip():
        st.warning("Please provide a game description first!")
    else:
        try:
            # We use the improved logic which now has its own status updates inside col1
            with col1:
                code = improve_code(prompt)
            
            st.success("Generation Complete! ✅")
            
            with st.expander("📝 View Final Source Code", expanded=True):
                st.code(code, language="python")
            
            st.download_button(
                label="📥 Download Runnable Python File",
                data=code,
                file_name="generated_game.py",
                mime="text/plain"
            )
            
            status_placeholder.success("Agent workflow completed successfully!")
            
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            status_placeholder.error("Workflow failed.")

# --- Footer ---
st.divider()
st.caption("Powered by Groq Llama-3.3 + Google Gemini 1.5 | Built for rapid prototyping.")