# backend/chatbot/ollama_client.py

import ollama


def generate_response(question, context, intent):

    if intent == "procedure":
        instruction = """
You are a technical assistant.
The user wants a procedure.
Give clear numbered steps.
Do not skip important steps.
"""

    elif intent == "troubleshooting":
        instruction = """
You are a technical support assistant.
The user has a problem.
First identify the likely cause.
Give only relevant checks and fixes.
Do not give the full setup procedure unless needed.
"""

    else:
        instruction = """
You are a helpful technical assistant.
Explain the answer clearly and simply.
"""


    prompt = f"""
{instruction}

Use only the information below.

Context:
{context}

User question:
{question}

Answer:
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