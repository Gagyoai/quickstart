# Gagyo AI Developer Quickstart & Docs

Official developer quickstart, runnable SDK examples, architecture overview, and integration guides for the **Gagyo AI Inference API** (`https://api.gagyoai.com/v1`).

- **Live API Docs:** https://api.gagyoai.com/docs
- **Developer Console (API Keys & Billing):** https://api.gagyoai.com
- **Main Website:** https://gagyoai.com
- **Support:** support@gagyoai.com

---

## Why Gagyo AI

- **1-Line OpenAI SDK Compatibility:** Works out of the box with official `openai` Python and Node.js SDKs, LangChain, CrewAI, PydanticAI, Vercel AI SDK, Cursor, Cline, and n8n.
- **Flat INR Pricing (Input & Output):** Same flat rate per 1M input and output tokens with no 3x-4x output markup.
- **Up to 1M Context Window:** Automatic long-context handling and invisible multi-cluster failover.
- **Zero Prompt Logging:** Prompts and completions are never persisted or used for model training.
- **India-Native Billing:** Prepaid INR via UPI/cards with instant 18% GST tax invoices (SAC 998314, 100% ITC claimable).

---

## Models & Flat INR Pricing

| Model ID | Context Window | Input / 1M | Output / 1M | Best For |
| :--- | :--- | :--- | :--- | :--- |
| `glm-5.3-flash` | 390K tokens | ₹12.00 | ₹12.00 | Ultra-low-cost chat, extraction, classification |
| `deepseek-v4-flash` | 1M tokens | ₹18.00 | ₹18.00 | Coding, reasoning, 1M RAG, Indian multilingual apps |
| `minimax-m2.7` | 180K tokens | ₹22.00 | ₹22.00 | Document Q&A, structured extraction, agent workflows |

See [docs/models-and-pricing.md](docs/models-and-pricing.md) for rate-limit headers, endpoints, and error codes.

---

## Quickstart

### 1. Set your API key

Generate a virtual API key in the [Developer Console](https://api.gagyoai.com) and export it as an environment variable (never hardcode keys in source files):

```bash
export GAGYO_API_KEY="sk-your-api-key"
```

### 2. Python (`openai` SDK)

```bash
pip install openai
python3 examples/python/quickstart.py
```

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.gagyoai.com/v1",
    api_key=os.environ["GAGYO_API_KEY"],
)

response = client.chat.completions.create(
    model="glm-5.3-flash",
    messages=[
        {"role": "system", "content": "You are a concise engineering assistant."},
        {"role": "user", "content": "Explain UPI Autopay in 2 bullet points."},
    ],
)
print(response.choices[0].message.content)
```

### 3. Node.js / TypeScript (`openai` SDK)

```bash
npm install openai
node examples/node/quickstart.mjs
```

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.gagyoai.com/v1",
  apiKey: process.env.GAGYO_API_KEY,
});

const response = await client.chat.completions.create({
  model: "deepseek-v4-flash",
  messages: [{ role: "user", content: "Write a regex for Indian GSTIN." }],
});
console.log(response.choices[0].message.content);
```

### 4. cURL

```bash
bash examples/curl/chat.sh
```

```bash
curl https://api.gagyoai.com/v1/chat/completions \
  -H "Authorization: Bearer ${GAGYO_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-5.3-flash",
    "messages": [{"role": "user", "content": "Hello from Bengaluru!"}]
  }'
```

### 5. LangChain / Coding Agents / n8n

**LangChain (`langchain-openai`):**

```python
import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="minimax-m2.7",
    openai_api_base="https://api.gagyoai.com/v1",
    openai_api_key=os.environ["GAGYO_API_KEY"],
    temperature=0.3,
)

print(llm.invoke("Summarize India DPDP Act 2023 in 3 bullets.").content)
```

**Cursor / Cline / Continue / n8n (OpenAI-Compatible Provider):**

```text
Provider Type : OpenAI Compatible
Base URL      : https://api.gagyoai.com/v1
API Key       : <your virtual key from api.gagyoai.com>
Model ID      : deepseek-v4-flash   (or glm-5.3-flash / minimax-m2.7)
```

---

## Documentation Index

- **[Models, Endpoints, Rate Limits & Error Codes](docs/models-and-pricing.md)**
- **[Architecture & Tech Stack Standards](docs/architecture-and-stack.md)**
- **[Security, Privacy & GST Billing](docs/security-and-privacy.md)**
- **[Runnable Examples](examples/)**
  - [Python Quickstart](examples/python/quickstart.py)
  - [Python SSE Streaming](examples/python/streaming.py)
  - [Python Tool Calling](examples/python/tool_calling.py)
  - [Python JSON Mode](examples/python/json_mode.py)
  - [Node.js Quickstart](examples/node/quickstart.mjs)
  - [Node.js SSE Streaming](examples/node/streaming.mjs)
  - [cURL Chat Completion](examples/curl/chat.sh)

---

## License

MIT License. See [LICENSE](LICENSE).
