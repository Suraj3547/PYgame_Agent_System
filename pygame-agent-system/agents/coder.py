from utils.llm_handler import groq_client

def write_code(prompt):
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a PyGame expert. Write clean, complete, runnable Python code only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=4000,
        temperature=0.7
    )
    return response.choices[0].message.content