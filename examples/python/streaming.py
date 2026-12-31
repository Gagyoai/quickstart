"""Server-Sent Events (SSE) streaming example using Gagyo AI."""

import os
from openai import OpenAI

api_key = os.environ.get("GAGYO_API_KEY")
if not api_key:
    raise SystemExit("Set GAGYO_API_KEY in your environment before running this script.")

client = OpenAI(
    base_url=os.environ.get("GAGYO_BASE_URL", "https://api.gagyoai.com/v1"),
    api_key=api_key,
)

stream = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[{"role": "user", "content": "Write a minimal FastAPI healthcheck endpoint."}],
    stream=True,
)

for chunk in stream:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    if delta.content:
        print(delta.content, end="", flush=True)
print()
