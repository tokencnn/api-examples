#!/usr/bin/env python3
"""
TokenCNN Multi-Model Fallback Example

This example demonstrates automatic fallback between models.
If the primary model fails or is overloaded, the system
automatically tries alternative models.

Prerequisites:
    pip install openai

Usage:
    export TOKENCNN_API_KEY="your-api-key"
    python multi_model_fallback.py
"""

import os
import time
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("TOKENCNN_API_KEY", "your...key-here"),
    base_url="https://api.tokencnn.com/v1"
)

def chat_with_fallback(models, messages, max_retries=2):
    """
    Try models in order until one succeeds.
    
    Args:
        models: List of model names to try
        messages: Chat messages
        max_retries: Max retries per model
    
    Returns:
        Response content string, or None if all failed
    """
    for model in models:
        for attempt in range(max_retries + 1):
            try:
                print(f"  → Trying model: {model} (attempt {attempt + 1})")
                response = client.chat.completions.create(
                    model=model,
                    messages=messages,
                    temperature=0.7,
                    max_tokens=200,
                    timeout=30
                )
                content = response.choices[0].message.content
                print(f"  ✓ Success with {model}")
                return content
            except Exception as e:
                print(f"  ✗ {model} failed: {type(e).__name__}: {e}")
                if attempt < max_retries:
                    wait = 2 ** attempt
                    print(f"    Retrying in {wait}s...")
                    time.sleep(wait)
    print("  ✗ All models exhausted")
    return None


def main():
    """Demonstrate multi-model fallback."""
    # Preferred models in priority order
    models = [
        "gpt-4o",
        "gpt-4o-mini",
        "claude-3.5-sonnet",
        "deepseek-v3",
        "qwen-max"
    ]
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain the concept of fallback in one sentence."}
    ]
    
    print("Multi-Model Fallback Example")
    print("=" * 40)
    print(f"Model priority: {', '.join(models)}")
    print()
    
    result = chat_with_fallback(models, messages)
    
    if result:
        print(f"\nFinal response:\n{result}")
    else:
        print("\nAll models failed.")

if __name__ == "__main__":
    main()
