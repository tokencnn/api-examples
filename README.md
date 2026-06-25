# TokenCNN API Examples

![GitHub stars](https://img.shields.io/github/stars/tokencnn/api-examples?style=social)
![GitHub license](https://img.shields.io/github/license/tokencnn/api-examples)
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![JavaScript](https://img.shields.io/badge/javascript-ES6+-yellow.svg)

[TokenCNN](https://tokencnn.com) — China's leading AI Gateway, providing unified access to **243+ models** across **10+ AI providers** through a single OpenAI-compatible API.

## 🌟 Overview

TokenCNN simplifies AI integration for Chinese developers by offering:

- **🔌 One API, Many Models** — Use a single OpenAI-compatible endpoint to access models from OpenAI, Anthropic, Google, DeepSeek, Qwen, Baidu, ByteDance, Zhipu AI, and more
- **⚡ High Performance** — Intelligent routing, load balancing, and automatic retries ensure low latency
- **💰 Cost Optimization** — Automatic fallback and model selection to minimize costs
- **🌐 Full Chinese Support** — Chinese documentation, WeChat/QQ support, and local payment methods
- **📊 Analytics Dashboard** — Track usage, costs, and latency in real-time

## 🚀 Quick Start

### Prerequisites

1. Sign up at [tokencnn.com](https://tokencnn.com) and get your API key
2. Set your API key as an environment variable:

```bash
export TOKENCNN_API_KEY="your-api-key-here"
```

### Python (OpenAI SDK)

TokenCNN is fully compatible with the OpenAI Python SDK:

```python
from openai import OpenAI

client = OpenAI(
    api_key="your-api-key-here",
    base_url="https://api.tokencnn.com/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

See [python/chat_completion.py](python/chat_completion.py) for a complete example.

### JavaScript (Node.js)

```javascript
import OpenAI from 'openai';

const openai = new OpenAI({
    apiKey: "your-api-key-here",
    baseURL: "https://api.tokencnn.com/v1"
});

const response = await openai.chat.completions.create({
    model: "gpt-4o",
    messages: [{ role: "user", content: "Hello!" }]
});

console.log(response.choices[0].message.content);
```

See [javascript/chat.js](javascript/chat.js) for a complete example.

### cURL

```bash
curl https://api.tokencnn.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKENCNN_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

See [curl/example.sh](curl/example.sh) for a complete example.

## 📚 Examples

| Example | Language | Description |
|---------|----------|-------------|
| [Chat Completion](python/chat_completion.py) | Python | Basic chat completion using OpenAI SDK |
| [Streaming](python/streaming.py) | Python | Stream responses token-by-token |
| [Multi-Model Fallback](python/multi_model_fallback.py) | Python | Automatic fallback between models |
| [Chat Completion](javascript/chat.js) | JavaScript | Chat completion in Node.js |
| [cURL Examples](curl/example.sh) | Bash | API calls via cURL |

## 🤖 Supported Models

TokenCNN supports **243+ models** from **10+ providers**, including:

| Provider | Models |
|----------|--------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4, GPT-3.5-turbo, o1, o1-mini |
| **Anthropic** | Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Haiku |
| **Google** | Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash |
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1, DeepSeek-Coder |
| **Qwen (Alibaba)** | Qwen-Max, Qwen-Plus, Qwen-Turbo, Qwen2.5 |
| **Zhipu AI** | GLM-4, GLM-4-Plus, GLM-4-Air |
| **Baidu** | ERNIE 4.0, ERNIE 3.5 |
| **ByteDance** | Doubao-Pro, Doubao-Lite |
| **Moonshot** | Moonshot-v1, Moonshot-v1-8k |
| **01.AI (Yi)** | Yi-Lightning, Yi-Spark |

> 📖 Full model list: [https://tokencnn.com/models](https://tokencnn.com/models)

## 💰 Pricing

Competitive pricing with pay-as-you-go billing. Visit [tokencnn.com/pricing](https://tokencnn.com/pricing) for current rates.

## 📖 Documentation

- [API Reference](https://tokencnn.com/docs)
- [Quick Start Guide](https://tokencnn.com/docs/quickstart)
- [Pricing](https://tokencnn.com/pricing)
- [Model List](https://tokencnn.com/models)

## 🛠️ Support

- 📧 Email: support@tokencnn.com
- 💬 WeChat: TokenCNN
- 📱 QQ Group: [Join our QQ group]

## 📄 License

This repository is licensed under the MIT License. See [LICENSE](LICENSE) for details.
