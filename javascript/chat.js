/**
 * TokenCNN JavaScript Chat Completion Example
 *
 * This example demonstrates chat completion using the OpenAI-compatible
 * TokenCNN API endpoint from Node.js.
 *
 * Prerequisites:
 *     npm install openai
 *
 * Usage:
 *     export TOKENCNN_API_KEY="your-api-key"
 *     node chat.js
 */

import OpenAI from 'openai';

const openai = new OpenAI({
    apiKey: process.env.TOKENCNN_API_KEY || 'your-api-key-here',
    baseURL: 'https://api.tokencnn.com/v1',
});

async function chatCompletion() {
    try {
        const response = await openai.chat.completions.create({
            model: 'gpt-4o',
            messages: [
                { role: 'system', content: 'You are a helpful assistant.' },
                { role: 'user', content: 'What is the capital of Japan?' },
            ],
            temperature: 0.7,
            max_tokens: 150,
        });

        console.log('Response:');
        console.log(response.choices[0].message.content);
        console.log(`\nModel used: ${response.model}`);
        console.log(`Tokens used: ${response.usage.total_tokens}`);
    } catch (error) {
        console.error('Error:', error.message);
    }
}

async function streamChat() {
    try {
        const stream = await openai.chat.completions.create({
            model: 'gpt-4o',
            messages: [
                { role: 'user', content: 'Write a haiku about coding.' },
            ],
            stream: true,
        });

        console.log('\nStreaming response:');
        for await (const chunk of stream) {
            const content = chunk.choices[0]?.delta?.content || '';
            process.stdout.write(content);
        }
        console.log('\n\n[Stream complete]');
    } catch (error) {
        console.error('Error:', error.message);
    }
}

// Run examples
console.log('=== Basic Chat Completion ===');
await chatCompletion();

console.log('\n=== Streaming Chat ===');
await streamChat();
