import os
import requests
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")

# OpenRouter endpoint
URL = "https://openrouter.ai/api/v1/chat/completions"


def ask_ai(prompt: str) -> str:
    """
    Sends a prompt to OpenRouter API and returns the response text.
    """

    if not API_KEY:
        raise Exception("Missing OPENROUTER_API_KEY in environment variables")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(URL, headers=headers, json=payload)

    # Check for HTTP errors
    if response.status_code != 200:
        print("Error:", response.text)
        return "Request failed"

    data = response.json()

    # Extract AI response safely
    return data["choices"][0]["message"]["content"]


def main():
    """
    CLI entry point
    """

    if len(sys.argv) < 2:
        print("Usage: python main.py \"your prompt here\"")
        return

    prompt = " ".join(sys.argv[1:])
    result = ask_ai(prompt)

    print("\n🤖 KODECAMP 6.0 AI4D :) AI Response:\n")
    print(result)


if __name__ == "__main__":
    main()