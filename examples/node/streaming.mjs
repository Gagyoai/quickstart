import OpenAI from "openai";

const apiKey = process.env.GAGYO_API_KEY;
if (!apiKey) {
  console.error("Set GAGYO_API_KEY in your environment before running this script.");
  process.exit(1);
}

const client = new OpenAI({
  baseURL: process.env.GAGYO_BASE_URL || "https://api.gagyoai.com/v1",
  apiKey,
});

const stream = await client.chat.completions.create({
  model: "glm-5.3-flash",
  messages: [{ role: "user", content: "Give 3 tips for optimizing LLM latency in production." }],
  stream: true,
});

for await (const chunk of stream) {
  const text = chunk.choices?.[0]?.delta?.content;
  if (text) process.stdout.write(text);
}
process.stdout.write("\n");
