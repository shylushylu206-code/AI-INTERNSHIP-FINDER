import ollama

def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.
    ...
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]