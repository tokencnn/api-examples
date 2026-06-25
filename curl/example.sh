#!/usr/bin/env bash
# =============================================================================
# TokenCNN API Examples — cURL
# =============================================================================
# This script demonstrates various API calls to TokenCNN using cURL.
#
# Prerequisites:
#     curl, jq (optional, for pretty output)
#
# Usage:
#     export TOKENCNN_API_KEY="your-api-key-here"
#     chmod +x example.sh
#     ./example.sh
# =============================================================================

set -euo pipefail

API_KEY="${TOKENCNN_API_KEY:-your-api-key-here}"
BASE_URL="https://api.tokencnn.com/v1"

echo "=========================================="
echo " TokenCNN API Examples (cURL)"
echo "=========================================="
echo

# -----------------------------------------------------------------------------
# 1. Basic Chat Completion
# -----------------------------------------------------------------------------
echo "1. Basic Chat Completion"
echo "------------------------"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "What is the capital of France?"}
    ],
    "temperature": 0.7,
    "max_tokens": 150
  }' | jq '.choices[0].message.content, .usage' 2>/dev/null || echo "(install jq for formatted output)"
echo

# -----------------------------------------------------------------------------
# 2. Streaming Chat Completion
# -----------------------------------------------------------------------------
echo "2. Streaming Chat Completion"
echo "---------------------------"
# Note: For streaming with curl, each SSE chunk is printed as it arrives
curl -s -N "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Count from 1 to 5."}
    ],
    "stream": true
  }' 2>/dev/null | while IFS= read -r line; do
    # Parse SSE data lines
    if [[ "$line" =~ ^data:\ (.*)$ ]]; then
        chunk="${BASH_REMATCH[1]}"
        # Skip [DONE] signal
        if [[ "$chunk" != "[DONE]" ]]; then
            content=$(echo "$chunk" | jq -r '.choices[0].delta.content // empty' 2>/dev/null)
            if [[ -n "$content" ]]; then
                echo -n "$content"
            fi
        fi
    fi
done
echo -e "\n"

# -----------------------------------------------------------------------------
# 3. List Available Models
# -----------------------------------------------------------------------------
echo "3. List Available Models"
echo "-----------------------"
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" \
  | jq '.data[].id' 2>/dev/null | head -20
echo "... (243+ models available)"
echo

echo "=========================================="
echo " Examples complete!"
echo "=========================================="
