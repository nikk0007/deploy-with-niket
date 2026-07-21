"""
Real World Use Case: Estimating LLM API Cost Before You Send a Request
Counting tokens locally lets you estimate cost upfront, instead of
finding out after the API call has already been billed
"""

import tiktoken

# NOTE: These are placeholder example rates for demonstration only.
# Always check the current, official pricing page for real numbers
# before using this in an actual cost calculation.
EXAMPLE_PRICE_PER_1K_INPUT_TOKENS_USD = 0.005
EXAMPLE_PRICE_PER_1K_OUTPUT_TOKENS_USD = 0.015


def estimate_request_cost(prompt: str, expected_output_tokens: int, model: str = "gpt-4o"):
    encoder = tiktoken.encoding_for_model(model)
    input_tokens = len(encoder.encode(prompt))

    input_cost = (input_tokens / 1000) * EXAMPLE_PRICE_PER_1K_INPUT_TOKENS_USD
    output_cost = (expected_output_tokens / 1000) * EXAMPLE_PRICE_PER_1K_OUTPUT_TOKENS_USD
    total_cost = round(input_cost + output_cost, 6)

    return {
        "input_tokens": input_tokens,
        "expected_output_tokens": expected_output_tokens,
        "estimated_cost_usd": total_cost,
    }


prompt = (
    "Summarize the following incident report: the payments-service pods "
    "in the ai-prod namespace restarted 6 times in the last hour due to "
    "an out-of-memory error, and suggest a remediation plan."
)

estimate = estimate_request_cost(prompt, expected_output_tokens=200)
print(estimate)
