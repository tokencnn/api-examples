#!/usr/bin/env python3
"""
TokenCNN Chat Completion Example

This example demonstrates basic chat completion using the OpenAI-compatible
TokenCNN API endpoint.

Prerequisites:
    pip install openai

Usage:
    export TOKENCNN_API_KEY="your-api-key"
    python chat_completion.py
"""

import os
from openai import OpenAI

# Initialize the client with TokenCNN's base URL
client = OpenAI(
    api_key=os.environ.get("TOKE...EY", "your...key-here"),
    base_url="https://api.tokencnn.com/v1"
)

def chat_completion():
    """Send a chat completion request and print the response."""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the capital of France?"}
        ],
        temperature=0.7,
        max_tokens=150
    )
    
    print("Response:")
    print(response.choices[0].message.content)
    print(f"\nModel used: {response.model}")
    print(f"Tokens used: {response.usage.total_tokens}")

if __name__ == "__main__":
    chat_completion()
