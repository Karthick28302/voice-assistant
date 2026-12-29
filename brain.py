import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

history = [
    {"role": "system", "content": "You are a voice assistant. Answer in two short sentences, in plain text."}
]


def reply(text: str) -> str:
    history.append({"role": "user", "content": text})
    try:
        result = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=history[:1] + history[1:][-9:],
            reasoning_effort="low",
        )
    except Exception as error:
        history.pop()
        print("Error:", error)
        return "I could not get an answer."

    answer = result.choices[0].message.content
    history.append({"role": "assistant", "content": answer})
    return answer


if __name__ == "__main__":
    print(reply("What is Python?"))