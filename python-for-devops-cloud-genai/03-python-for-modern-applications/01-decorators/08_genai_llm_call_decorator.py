"""
Python Decorators - Real World Use Case in GenAI: Wrapping LLM API Calls

Decorators are used heavily around LLM and GenAI API calls:
- Retrying automatically when a provider returns a rate-limit error
- Timing each call to track latency
- Caching responses for identical prompts to save tokens and cost
- Tool-calling frameworks (like LangChain or agent SDKs) use decorators
  such as @tool to register a plain Python function as something
  an LLM agent can call

This example combines retry + timing into one reusable decorator
that could sit around any LLM API call.
"""

import time
from functools import wraps


def resilient_llm_call(max_attempts=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            attempt = 1
            while attempt <= max_attempts:
                try:
                    result = func(*args, **kwargs)
                    duration = time.perf_counter() - start
                    print(f"LLM call succeeded in {duration:.3f}s (attempt {attempt})")
                    return result
                except RuntimeError as e:
                    if attempt == max_attempts:
                        print(f"LLM call failed after {max_attempts} attempts: {e}")
                        raise
                    print(f"Rate limited on attempt {attempt}, retrying...")
                    attempt += 1
        return wrapper
    return decorator


# Simulates a rate-limited LLM API that succeeds on the second try
_call_attempts = {"count": 0}


@resilient_llm_call(max_attempts=3)
def generate_summary(prompt):
    _call_attempts["count"] += 1
    if _call_attempts["count"] < 2:
        raise RuntimeError("rate_limit_exceeded")
    return f"Summary generated for prompt: '{prompt[:30]}...'"


summary = generate_summary("Summarize the quarterly cloud spend report for the platform team")
print(summary)
