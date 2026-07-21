"""
Tokenization Basics with tiktoken
Encode text into tokens, then decode those tokens back into text
"""

import tiktoken

# encoding_for_model gives you the exact tokenizer that model uses internally
encoder = tiktoken.encoding_for_model("gpt-4o")

text = "Deploying the payments-service to ap-south-1 with 3 replicas."

# Text -> Tokens
tokens = encoder.encode(text)
print("Original text:", text)
print("Token IDs:", tokens)
print("Number of tokens:", len(tokens))

# Tokens -> Text (round trip)
decoded_text = encoder.decode(tokens)
print("Decoded text:", decoded_text)

# You can also inspect what each individual token looks like as raw bytes/text
print("\nToken breakdown:")
for token_id in tokens:
    piece = encoder.decode([token_id])
    print(f"  {token_id} -> '{piece}'")
