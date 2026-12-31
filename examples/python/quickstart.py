"""Basic chat completion using the official OpenAI Python SDK with Gagyo AI."""

import os
from openai import OpenAI

api_key = os.environ.get("GAGYO_API_KEY")
if not api_key:
    raise SystemExit("Set GAGYO_API_KEY in your environment before running this script.")

client = OpenAI(
    base_url=os.environ.get("GAGYO_BASE_URL", "https://api.gagyoai.com/v1"),
    api_key=api_key,
)

response = client.chat.completions.create(
    model="glm-5.3-flash",
    messages=[
        {"role": "system", "content": "You are a concise engineering assistant."},
        {"role": "user", "content": "Explain UPI Autopay in 2 bullet points."},
    ],
)

print(response.choices[0].message.content)
