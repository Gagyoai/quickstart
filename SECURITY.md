# Security Policy

## Reporting a Vulnerability

If you find a security issue in any Gagyo AI API, documentation, or sample code, please email **support@gagyoai.com** with the subject `[SECURITY] <summary>` instead of filing a public issue.

## API Key Best Practices

- Never hardcode or commit API keys, `.env` files, or bearer tokens.
- Use environment variables (`GAGYO_API_KEY`) and per-service virtual keys with RPM and INR spend limits from https://api.gagyoai.com.
- Revoke compromised keys immediately in the Developer Console.
