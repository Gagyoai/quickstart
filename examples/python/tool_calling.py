"""OpenAI-compatible tool / function calling example using Gagyo AI."""

import json
import os
from openai import OpenAI

api_key = os.environ.get("GAGYO_API_KEY")
if not api_key:
    raise SystemExit("Set GAGYO_API_KEY in your environment before running this script.")

client = OpenAI(
    base_url=os.environ.get("GAGYO_BASE_URL", "https://api.gagyoai.com/v1"),
    api_key=api_key,
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate_gst",
            "description": "Calculate 18% GST and total INR amount for a base invoice value.",
            "parameters": {
                "type": "object",
                "properties": {
                    "base_inr": {"type": "number", "description": "Base amount in INR"}
                },
                "required": ["base_inr"],
            },
        },
    }
]

response = client.chat.completions.create(
    model="minimax-m2.7",
    messages=[{"role": "user", "content": "Calculate 18% GST on a ₹10,000 invoice."}],
    tools=tools,
    tool_choice="auto",
)

message = response.choices[0].message
if message.tool_calls:
    for call in message.tool_calls:
        args = json.loads(call.function.arguments)
        base = float(args["base_inr"])
        gst = round(base * 0.18, 2)
        print(f"Tool called: {call.function.name}({args}) -> GST=₹{gst}, Total=₹{base + gst}")
else:
    print(message.content)
