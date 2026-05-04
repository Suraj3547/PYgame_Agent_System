from utils.llm_handler import gemini_model


def view_code(code):
    prompt = f"""
    Analyze this PyGame code and give a brief summary:
    - What the game does
    - Main features
    - Controls

    Code:
    {code}
    """
    response = gemini_model.generate_content(prompt)
    return response.text