# Here are common errors:
# Error	HTTP Code	Cause	Solution
# Rate limit exceeded	429	Too many requests too quickly	Retry with backoff
# Request timeout	408/504	The request took too long	Retry or reduce output length
# Invalid API key	401	Wrong or expired key	Check key configuration
# Context too large	400/413	Too many tokens in the request	Shorten the prompt or use a larger context model
# Server error	500/502/503	Provider-side issue	Retry with backoff
# Insufficient quota	402	Not enough credits	Add credits or choose another model


import os
import random
import time
from dotenv import load_dotenv
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    OpenAI,
    RateLimitError,
)

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise ValueError("Set OPENROUTER_API_KEY before running this script.")

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    timeout=30.0,
)

RETRYABLE_STATUS_CODES = {408, 429, 500, 502, 503, 504}


def retry_delay(attempt: int) -> float:
    return min((2 ** attempt) + random.uniform(0, 1), 10)


def call_with_retry(max_retries=3, **kwargs):
    for attempt in range(max_retries + 1):
        try:
            return client.chat.completions.create(**kwargs)

        except RateLimitError:
            if attempt == max_retries:
                raise
            wait_time = retry_delay(attempt)
            print(f"Rate limited. Retrying in {wait_time:.1f}s.")
            time.sleep(wait_time)

        except (APITimeoutError, APIConnectionError):
            if attempt == max_retries:
                raise
            wait_time = retry_delay(attempt)
            print(f"Temporary connection problem. Retrying in {wait_time:.1f}s.")
            time.sleep(wait_time)

        except APIStatusError as error:
            if error.status_code not in RETRYABLE_STATUS_CODES or attempt == max_retries:
                raise
            wait_time = retry_delay(attempt)
            print(f"API error {error.status_code}. Retrying in {wait_time:.1f}s.")
            time.sleep(wait_time)

response = call_with_retry(
    max_retries=3,
    model="openai/gpt-5.4-mini",
    messages=[
        {"role": "user", "content": "Explain TCP vs UDP in one paragraph."},
    ],
    max_completion_tokens=300,
)
print(response)
print(response.choices[0].message.content)
