"""
Pydantic Nested Models - Real World Use Case: OpenAI-style Chat Completion Response
Models a simplified chat completion API response with nested Message, Choice and Usage
"""

from pydantic import BaseModel
from typing import List


class Message(BaseModel):
    role: str
    content: str


class Choice(BaseModel):
    index: int
    message: Message
    finish_reason: str


class Usage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class ChatCompletionResponse(BaseModel):
    id: str
    model: str
    choices: List[Choice]
    usage: Usage


response_data = {
    "id": "chatcmpl-abc123",
    "model": "gpt-4o-mini",
    "choices": [
        {
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "Nested models help you validate structured API responses."
            },
            "finish_reason": "stop"
        }
    ],
    "usage": {
        "prompt_tokens": 24,
        "completion_tokens": 18,
        "total_tokens": 42
    }
}

response = ChatCompletionResponse(**response_data)
print(response)
print("Model reply:", response.choices[0].message.content)
print(f"Total tokens used: {response.usage.total_tokens}")
