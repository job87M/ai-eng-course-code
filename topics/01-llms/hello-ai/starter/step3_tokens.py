"""Step 3: count tokens yourself, then compare with what the API billed."""
import tiktoken

from common import MODEL, get_client, save

text = "Tokenization splits unusual words like antidisestablishmentarianism into pieces."
enc = tiktoken.get_encoding("o200k_base")

# TODO: pieces = each token of `text` decoded on its own;
#       api_tokens = usage.input_tokens from a call with input=text
pieces, api_tokens = [], 0
print(pieces)
print("tiktoken:", len(pieces), "| API input tokens:", api_tokens)
save("step3.json", {"tiktoken_count": len(pieces), "api_input_tokens": api_tokens})
