# Review

- Word overlap treats "refund" and "refunds" as different words, so a fair question can get "I don't know".
- With min_score of 1, a single shared common word is enough to call the model on irrelevant context.
- quote_best only quotes the first chunk, so tests cannot catch an answer that needed the second chunk.
