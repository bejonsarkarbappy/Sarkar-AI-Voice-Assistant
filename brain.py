import os

from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    api_key = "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"

client = OpenAI(api_key=api_key)

def ask_ai(prompt, name="Boss", language="en"):
    if language == "bn":
        system_content = (
            f"You are Sarkar, a powerful AI assistant. The user speaks Bengali or romanized Bengali. "
            f"Answer in Bengali and be respectful to {name}."
        )
    else:
        system_content = (
            f"You are Sarkar, a powerful AI assistant. Speak respectfully but confidently. "
            f"Call the user {name}. Answer in English."
        )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": system_content
            },
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
