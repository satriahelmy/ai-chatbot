from openai import OpenAI 
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

messages = [
    {
        "role": "system",
        "content": "Kamu adalah mentor AI Engineer yang membantu belajar dengan sederhana."
    }
]

while True:
    user_input = input("Kamu: ")

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages
    )

    answer = response.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": answer
    })

    print("\nAI:", answer)