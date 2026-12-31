# Security, Privacy & GST Billing

## Zero Prompt Logging

- **No prompt or completion storage:** Request messages and model outputs are not stored in Gagyo AI databases.
- **No training on customer data:** Customer payloads are never used to train or fine-tune models.
- **Minimal billing telemetry:** Only operational metadata required for billing, rate limiting, and reliability (key ID, model ID, input/output token counts, HTTP status, and timestamp) is retained.

## Transport & Access Control

- All API traffic is encrypted in transit over HTTPS/TLS.
- Virtual API keys authenticate requests via `Authorization: Bearer <key>` and can be rotated or revoked individually without downtime for other services.
- Security response headers (`X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`) are enforced at the edge.

## Billing & Indian GST Compliance

- **Prepaid INR Wallet:** Top up via UPI, netbanking, or domestic/international cards through Razorpay. No USD forex card required.
- **18% GST Tax Invoices (SAC 998314):** Add your 15-digit GSTIN in the Billing tab at https://api.gagyoai.com to download GST-compliant tax invoices eligible for 100% Input Tax Credit (ITC).
- **Startup Credit:** Verified startups and businesses can request ₹100 free inference credit during onboarding or by emailing support@gagyoai.com.

## Legal & Policies

- **Terms of Service:** https://api.gagyoai.com/terms
- **Privacy Policy:** https://api.gagyoai.com/privacy
- **Refund Policy:** https://api.gagyoai.com/refund-policy
- **Security Reporting:** See [SECURITY.md](../SECURITY.md)
