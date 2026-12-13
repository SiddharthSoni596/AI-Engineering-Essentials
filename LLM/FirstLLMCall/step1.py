# pip install openai python-dotenv tiktoken
import os
from pprint import pprint

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise ValueError("Set OPENROUTER_API_KEY before running this script.")

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
)

response = client.chat.completions.create(
    model="meta/muse-ember-1.1:free",
    messages=[
        {
            "role": "system",
            "content": "You are a senior software engineer. Give concise, practical answers.",
        },
        {
            "role": "user",
            "content": "What are the two most important things to know about database indexing?",
        },
    ],
    max_completion_tokens=300,
)

answer = response.choices[0].message
pprint(answer)

if response.usage:
    print(
        f"\nTokens used - Input: {response.usage.prompt_tokens}, "
        f"Output: {response.usage.completion_tokens}, "
        f"Total: {response.usage.total_tokens}"
    )