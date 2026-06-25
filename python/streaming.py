#!/usr/bin/env python3
"""
TokenCNN Streaming Example

This example demonstrates streaming responses from TokenCNN API,
receiving tokens one by one as they are generated.

Prerequisites:
    pip install openai

Usage:
    export TOKENCNN_API_KEY="your-api-key"
    python streaming.py
"""

import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("TOKENCNN_API_KEY", "your...key-here"),
    base_url="https://api.tokencnn.com/v1"
)

def stream_response():
    """Stream a response token-by-token from the API."""
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "Write a short poem about artificial intelligence."}
        ],
        temperature=0.8,
        max_tokens=200,
        stream=True  # Enable streaming
    )
    
    print("Streaming response:")
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n\n[Stream complete]")

if __name__ == "__main__":
    stream_response()
