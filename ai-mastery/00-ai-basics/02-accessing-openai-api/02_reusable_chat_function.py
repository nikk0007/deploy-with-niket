"""
DEMO 2: A Reusable Assistant Function + Basic Multi-Turn Conversation

Use case: instead of copy-pasting the API call everywhere, wrap it in one
function you can reuse. This also shows how to keep a short conversation
going, since the API itself does not remember previous messages for you -
your code has to resend the relevant history each time.

Requires the same .env setup as demo 1.

Run this file directly:  python 02_reusable_chat_function.py
"""

from dotenv import load_dotenv
from openai import OpenAI, APIConnectionError, RateLimitError, APIStatusError

load_dotenv()
client = OpenAI()


def ask_assistant(input_data, instructions="You are a helpful assistant.", model="gpt-5-mini"):
    """
    A small reusable wrapper around client.responses.create().

    `input_data` can be a plain string for a single question, or a list of
    role-tagged dictionaries (like {"role": "user", "content": "..."}) when
    you need to carry conversation history forward.

    Returns the assistant's reply as plain text, or a friendly error
    message if something goes wrong - a real app should never crash
    just because an API call failed.
    """
    try:
        response = client.responses.create(
            model=model,
            instructions=instructions,
            input=input_data,
        )
        return response.output_text
    except RateLimitError:
        return "Rate limit hit - you're sending requests too fast. Slow down and retry shortly."
    except APIConnectionError:
        return "Could not reach OpenAI's servers. Check your internet connection."
    except APIStatusError as e:
        return f"OpenAI API returned an error (status {e.status_code}). Check your API key and billing credits."


# ---------------------------------------------------------------------------
# 1. A single, one-off question - `input_data` is just a plain string.
# ---------------------------------------------------------------------------
first_reply = ask_assistant(
    "What's the fastest metro line from Rajiv Chowk to Indira Gandhi International Airport?",
    instructions="You are a concise Delhi Metro route assistant. Answer in 2 sentences max.",
)
print("Q1:", first_reply)


# ---------------------------------------------------------------------------
# 2. A follow-up question that depends on the first answer. Since the API
#    does not remember earlier turns automatically, WE build the history
#    ourselves as a list of role-tagged messages and send the whole thing
#    again on every call.
# ---------------------------------------------------------------------------
conversation_history = [
    {"role": "user", "content": "What's the fastest metro line from Rajiv Chowk to Indira Gandhi International Airport?"},
    {"role": "assistant", "content": first_reply},
    {"role": "user", "content": "And roughly how much will that ticket cost?"},
]

follow_up_reply = ask_assistant(
    conversation_history,
    instructions="You are a concise Delhi Metro route assistant. Answer in 2 sentences max.",
)
print("\nQ2 (follow-up, using conversation history):", follow_up_reply)
