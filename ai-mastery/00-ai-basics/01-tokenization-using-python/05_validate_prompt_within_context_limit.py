"""
Real World Use Case: Validating a Prompt Fits Within the Context Window
Check token count locally BEFORE calling the API, so you catch an
oversized prompt instantly instead of waiting for the API to reject it
"""

import tiktoken

# Example context window sizes - always confirm current limits
# on the official model documentation before relying on these in production
MODEL_CONTEXT_LIMITS = {
    "gpt-4o": 128_000,
    "gpt-3.5-turbo": 16_000,
}


def validate_prompt_fits(prompt: str, model: str = "gpt-4o", reserved_for_output: int = 1000):
    encoder = tiktoken.encoding_for_model(model)
    prompt_tokens = len(encoder.encode(prompt))
    context_limit = MODEL_CONTEXT_LIMITS.get(model)

    if context_limit is None:
        raise ValueError(f"Unknown context limit for model '{model}'")

    available_tokens = context_limit - reserved_for_output

    if prompt_tokens > available_tokens:
        raise ValueError(
            f"Prompt has {prompt_tokens} tokens, but only {available_tokens} "
            f"are available after reserving {reserved_for_output} tokens for the response"
        )

    return {
        "prompt_tokens": prompt_tokens,
        "available_tokens": available_tokens,
        "fits": True,
    }


short_prompt = "Explain what a Kubernetes namespace is in one paragraph."
result = validate_prompt_fits(short_prompt, model="gpt-4o")
print(result)
