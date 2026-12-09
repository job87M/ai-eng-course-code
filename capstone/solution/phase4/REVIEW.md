# Review

- Retrieval matches whole words, so "rotate" does not match "rotates" and a fair question can miss its chunk.
- The scorer only looks for a substring, so "I don't know about 6" would pass the question whose answer is 6.
- The agent trusts the text of the notes: anyone who can edit them can put instructions in front of the model.
- The chat trims by message count, not tokens, so a few very long messages can still overflow the context.
