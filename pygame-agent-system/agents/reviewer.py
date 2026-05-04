from utils.llm_handler import gemini_client
from openai import OpenAI


def review_code(code):
    prompt = f"""
    Check this PyGame code for:
    - Syntax errors
    - Runtime errors  
    - Missing imports

    If perfect say ONLY: NO ERRORS
    Else list the issues only.

    Code:
    {code}
    """
    
    # Handle OpenRouter (OpenAI-compatible)
    if isinstance(gemini_client, OpenAI):
        response = gemini_client.chat.completions.create(
            model="google/gemini-2.0-flash-001", # OpenRouter model naming
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    
    # Handle Google GenAI SDK
    response = gemini_client.models.generate_content(
        model="gemini-2.0-flash", 
        contents=prompt
    )
    return response.text