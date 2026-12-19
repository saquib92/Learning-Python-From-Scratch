import os

from openai import OpenAI


key = os.getenv("OPENAI_API_KEY")
if not key:
    raise RuntimeError("Set OPENAI_API_KEY before running this script.")

messages = []

client = OpenAI(api_key=key)


def completion(message):
    global messages
    messages.append(
        {
            "role": "user",
            "content": message,
        }
    )

    chat_completion = client.chat.completions.create(
        messages=messages,
        model="gpt-4o",
    )

    message = {
        "role": "assistant",
        "content": chat_completion.choices[0].message.content,
    }
    messages.append(message)
    print(f"Jarvis: {message['content']}")


if __name__ == "__main__":
    print("Jarvis: Hi I am Jarvis, How may I help you\n")
    while True:
        user_question = input()
        print(f"User: {user_question}")
        completion(user_question)
