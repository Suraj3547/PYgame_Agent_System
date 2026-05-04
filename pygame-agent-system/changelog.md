# Changelog

All notable changes to the PyGame Agent System will be documented in this file.

## [Unreleased] - 2026-05-02

### Added
- **OpenRouter Support**: Implemented automatic detection and support for OpenRouter API keys in the Gemini agents.
- **Hybrid LLM Client**: Added `openai` client bridge in `utils/llm_handler.py` to handle OpenAI-compatible providers like OpenRouter.

### Fixed
- **API Key Validation Error**: Fixed `400 INVALID_ARGUMENT` error caused by using OpenRouter keys with the Google Generative AI SDK.
- **Reviewer Agent Routing**: Updated `agents/reviewer.py` to correctly route requests and use proper model identifiers (`google/gemini-2.0-flash-001`) when using OpenRouter.

### Changed
- **Environment Configuration**: Updated `.env` with new user-provided Groq and Gemini/OpenRouter keys.
- **LLM Handler Logic**: Modified `get_gemini_client` to switch between `google-genai` and `openai` clients based on key prefix.

### Infrastructure
- **Streamlit Execution**: Configured the system to run using the system-level Streamlit installation after identifying virtual environment path conflicts.
- **Process Management**: Implemented a workflow for stopping and restarting the Streamlit server during configuration changes.
