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

const response = await client.chat.completions.create({
  model: "deepseek-v4-flash",
  messages: [{ role: "user", content: "Write a regex for validating an Indian 15-character GSTIN." }],
});

console.log(response.choices[0].message.content);
