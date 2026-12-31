# Architecture & Integration Standards

This document describes the public technical design and standard integration practices for building production applications on Gagyo AI.

## 1. API Gateway Design

Gagyo AI exposes a standard OpenAI-compatible HTTP/HTTPS JSON & SSE interface at `https://api.gagyoai.com/v1`:

```text
Client App / Agent (OpenAI SDK, LangChain, Vercel AI SDK, IDE)
        |
        |  HTTPS (TLS) + Bearer Virtual Key
        v
  Gagyo AI Edge & API Gateway (api.gagyoai.com/v1)
        |--- Per-key Auth, RPM Enforcement & INR Budget Caps
        |--- Zero-Buffering SSE Streaming (flush per token)
        |--- Parameter Normalization & OpenAI Schema Compliance
        |--- Zero Prompt Persistence (token-count accounting only)
        v
  Multi-Cluster Inference Pool (Automatic Retry, Failover & Long-Context Overflow)
```

### Reliability & Latency
- **Zero-buffering streaming:** SSE chunks are flushed immediately to minimize time-to-first-token (TTFT) in chat UIs and voice pipelines.
- **Invisible multi-cluster failover:** Server-side retries, failover routing, and automatic long-context overflow (up to 1M tokens on `deepseek-v4-flash`) run transparently behind the same model ID and flat INR rate.
- **Response caching:** Identical deterministic requests can benefit from short-TTL edge caching where applicable.

---

## 2. Recommended Production Patterns

### Environment & Key Isolation
- Create separate virtual API keys per environment (`dev`, `staging`, `prod`) or per microservice.
- Assign an INR spend budget and RPM cap to each key so a runaway loop cannot exhaust your main wallet.
- Load keys exclusively via environment variables (`GAGYO_API_KEY`) or a secrets manager.

### Timeout & Retry Strategy
- Set client request timeouts appropriately for long-context or reasoning calls (30s-90s for non-streaming; shorter read timeout with `stream=True`).
- Retry only on `429`, `502`, `503`, or transient network errors using exponential backoff with jitter. Do not retry `400` or `401`.

### Model Routing by Workload
- Use `glm-5.3-flash` (₹12/1M) for high-volume extraction, routing, summarization, and classification.
- Use `deepseek-v4-flash` (₹18/1M) for coding agents, complex reasoning, multilingual Indian-language apps, and long-context RAG (up to 1M tokens).
- Use `minimax-m2.7` (₹22/1M) for tool-heavy agentic loops and structured document Q&A.

---

## 3. Gagyo AI Platform Ecosystem

Beyond the flagship Inference API (`api.gagyoai.com`), Gagyo AI offers two additional production modules using standard web and telephony protocols:

- **Voice AI Suite (`gagyoai.com`):** Real-time WebRTC website voice widget (1-line `<script>` embed) and SIP telephony calling agents with Hinglish and Indian regional language support, configurable with Gagyo AI models or BYO-LLM.
- **B2B Lead Intelligence (`gagyoai.com/lead-intelligence`):** Automated firmographic enrichment, SMTP/phone verification, and CRM hygiene workflows.
