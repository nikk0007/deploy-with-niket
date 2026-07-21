"""
DEMO 1: Your First OpenAI API Call

Before running this file:
  1. Create an account at https://platform.openai.com
  2. Add billing credits (minimum $5) under Settings -> Billing
  3. Generate an API key under Dashboard -> API Keys
  4. Create a file named exactly ".env" in this same folder with one line:
       OPENAI_API_KEY=your_key_here
  5. Install dependencies:
       pip install openai python-dotenv

Run this file directly:  python 01_setup_and_first_call.py
"""

from dotenv import load_dotenv
from openai import OpenAI

# Reads the .env file and loads OPENAI_API_KEY into the environment.
# Without this line, the OpenAI() client below has no way to find your key.
load_dotenv()

# The client automatically picks up OPENAI_API_KEY from the environment.
# You never hard-code the key directly in your source file - that key
# is the one thing in this whole file you should never commit to Git.
client = OpenAI()


# ---------------------------------------------------------------------------
# The modern, recommended way to call the API: the Responses API.
# One string in (`input`), one string out (`response.output_text`).
# ---------------------------------------------------------------------------
response = client.responses.create(
    model="gpt-5-mini",
    instructions="You are a friendly local guide who knows Indian cities well.",
    input="Hey, I just moved to Bangalore! Suggest 3 must-try street foods nearby.",
)

print("AI Response:")
print(response.output_text)


# ---------------------------------------------------------------------------
# You will also see plenty of existing tutorials and codebases using the
# older Chat Completions API instead. It still works and is supported
# indefinitely, it's just a bit more verbose. Both approaches are shown
# here so you can recognize either one when you see it.
# ---------------------------------------------------------------------------
# chat_response = client.chat.completions.create(
#     model="gpt-5-mini",
#     messages=[
#         {"role": "system", "content": "You are a friendly local guide who knows Indian cities well."},
#         {"role": "user", "content": "Hey, I just moved to Bangalore! Suggest 3 must-try street foods nearby."},
#     ],
# )
# print(chat_response.choices[0].message.content)
