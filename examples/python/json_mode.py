"""Structured JSON output example using Gagyo AI."""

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
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": "Return valid JSON with keys: city, state, country."},
        {"role": "user", "content": "Where is Bengaluru located?"},
    ],
)

print(response.choices[0].message.content)
