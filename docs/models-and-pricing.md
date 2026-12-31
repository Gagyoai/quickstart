# Models, Endpoints & Error Reference

## Base URL & Authentication

```text
Base URL : https://api.gagyoai.com/v1
Header   : Authorization: Bearer <GAGYO_API_KEY>
```

Create scoped virtual API keys per environment (dev, staging, production) in the Developer Console at https://api.gagyoai.com with individual RPM limits and INR spend budgets.

---

## Active Models & Flat INR Pricing

All models are billed at a flat rate across both input and output tokens (exclusive of 18% GST, 100% ITC claimable with GSTIN).

| Model ID | Max Context | Input / 1M Tokens | Output / 1M Tokens | Recommended Workloads |
| :--- | :--- | :--- | :--- | :--- |
| `glm-5.3-flash` | 390K tokens | ₹12.00 | ₹12.00 | High-volume chat, classification, lightweight extraction |
| `deepseek-v4-flash` | 1M tokens | ₹18.00 | ₹18.00 | Coding assistants, reasoning, 1M-context RAG, Indian languages |
| `minimax-m2.7` | 180K tokens | ₹22.00 | ₹22.00 | Multi-step agents, structured extraction, document Q&A |

---

## REST Endpoints

### `POST /v1/chat/completions`

OpenAI-compatible chat completions endpoint supporting:
- Non-streaming JSON responses
- Server-Sent Events (`"stream": true`) with zero proxy buffering
- Tool / function calling (`tools`, `tool_choice`)
- Structured JSON output (`response_format: {"type": "json_object"}`)

Reasoning models may emit `delta.reasoning_content` chunks prior to `delta.content` during streaming. Unsupported provider-specific parameters are safely dropped rather than failing requests.

### `GET /v1/models`

Lists active models available to the authenticated API key.

```bash
curl https://api.gagyoai.com/v1/models \
  -H "Authorization: Bearer ${GAGYO_API_KEY}"
```

---

## Rate Limit Headers

Responses include per-key rate-limit headers:

- `X-Ratelimit-Api_key-Limit-Requests`
- `X-Ratelimit-Api_key-Remaining-Requests`

---

## HTTP Error Codes

| Status | Meaning | Recommended Action |
| :--- | :--- | :--- |
| `401` | Invalid or revoked API key | Verify or regenerate the virtual key in the Developer Console. |
| `400` / `402` | Key budget exceeded or insufficient wallet balance | Top up your INR wallet via UPI/card or raise the key spend cap. |
| `429` | Requests-per-minute (RPM) limit exceeded | Apply exponential backoff with jitter or increase key RPM limit. |
| `502` / `503` | Transient capacity spike | Server-side retries and failover run automatically; retry after 1-2 seconds. |
