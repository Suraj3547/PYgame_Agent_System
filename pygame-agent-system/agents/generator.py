from utils.llm_handler import groq_client

def generate_code(prompt):
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """You are an elite PyGame developer. Your goal is to write high-quality, efficient, and complete game code.
Rules:
1. Return ONLY the code. No markdown code blocks (```), no explanations.
2. Include all necessary imports (pygame, random, sys, etc.).
3. Use a clear class-based structure or well-organized functions.
4. Ensure the game has a main loop, frame rate limiting (FPS), and a proper exit mechanism.
5. Add comments for clarity.
6. Handle basic assets with color placeholders (rects/circles) instead of external images to ensure it's runnable immediately."""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=4000,
        temperature=0.7
    )
    # Clean up any potential markdown formatting if the LLM ignores instructions
    code = response.choices[0].message.content
    if "```python" in code:
        code = code.split("```python")[1].split("```")[0]
    elif "```" in code:
        code = code.split("```")[1].split("```")[0]
    return code.strip()