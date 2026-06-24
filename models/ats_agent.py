import ollama

def get_resume_skills(resume_text):

    prompt = f"""
    Extract only technical skills.

    Return as comma separated list.

    Resume:

    {resume_text}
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