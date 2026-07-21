"""
Comparing Tokenizers Across Different Models
Different model families use different encodings, so the same text
can produce a different number of tokens depending on the model
"""

import tiktoken

text = "The Kubernetes deployment failed because the image tag was set to latest."

models_to_compare = [
    "gpt-4o",              # uses the o200k_base encoding
    "gpt-3.5-turbo",       # uses the cl100k_base encoding
    "text-embedding-3-small",  # also cl100k_base, but shown separately for clarity
]

for model_name in models_to_compare:
    encoder = tiktoken.encoding_for_model(model_name)
    tokens = encoder.encode(text)
    print(f"{model_name:>25} -> {len(tokens)} tokens (encoding: {encoder.name})")

# You can also load an encoding directly by name, without tying it to a model
cl100k = tiktoken.get_encoding("cl100k_base")
print("\nDirect encoding lookup 'cl100k_base':", len(cl100k.encode(text)), "tokens")
