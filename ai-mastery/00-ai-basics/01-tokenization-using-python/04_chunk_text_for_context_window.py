"""
Real World Use Case: Splitting Long Text Into Token-Limited Chunks
Useful when feeding a large log file or document into an LLM that
has a fixed context window - split by TOKEN count, not character count
"""

import tiktoken


def chunk_text_by_tokens(text: str, max_tokens_per_chunk: int, model: str = "gpt-4o"):
    encoder = tiktoken.encoding_for_model(model)
    tokens = encoder.encode(text)

    chunks = []
    for start in range(0, len(tokens), max_tokens_per_chunk):
        chunk_tokens = tokens[start:start + max_tokens_per_chunk]
        chunks.append(encoder.decode(chunk_tokens))

    return chunks


# Simulating a long cloud infrastructure log excerpt
log_excerpt = (
    "INFO: Starting deployment for payments-service in namespace ai-prod. "
    "INFO: Pulling image technova/payments-service:1.9.0. "
    "WARNING: Node ip-10-0-1-23 reporting high memory pressure. "
    "ERROR: Pod payments-service-7f9d8 restarted due to OOMKilled. "
    "INFO: Autoscaler increasing replica count from 3 to 5. "
    "INFO: Health checks passing on all replicas after scale-up."
)

chunks = chunk_text_by_tokens(log_excerpt, max_tokens_per_chunk=20)

print(f"Total chunks created: {len(chunks)}\n")
for i, chunk in enumerate(chunks, start=1):
    print(f"--- Chunk {i} ---")
    print(chunk.strip())
    print()
