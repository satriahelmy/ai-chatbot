from openai import OpenAI 
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

while True:
    user_input = input("Kamu: ")
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role" : "user",
                "content" : user_input
            }
        ]
    )

    answer = response.choices[0].message.content

    print("\nAI:", answer)