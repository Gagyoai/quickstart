#!/usr/bin/env bash
set -euo pipefail

: "${GAGYO_API_KEY:?Set GAGYO_API_KEY before running this script}"
BASE_URL="${GAGYO_BASE_URL:-https://api.gagyoai.com/v1}"

curl -sS "${BASE_URL}/chat/completions" \
  -H "Authorization: Bearer ${GAGYO_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-5.3-flash",
    "messages": [
      {"role": "user", "content": "Hello from India! Reply in one sentence."}
    ]
  }'
echo
