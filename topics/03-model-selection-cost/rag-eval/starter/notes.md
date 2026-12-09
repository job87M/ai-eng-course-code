# AI Engineering Notes

RAG stands for Retrieval-Augmented Generation. It helps language models answer questions using
private documents. The main steps are: load documents, split into chunks, embed the chunks,
store the vectors, retrieve the most relevant chunks, and generate an answer.

Chunk size is important. Too big and the model gets distracted. Too small and important context
is lost. A good starting point is 500 to 1000 characters with some overlap.

Chroma is a simple vector database that runs on your laptop. You can later move to LanceDB,
FAISS, Pinecone, or Weaviate if you need more scale.

Temperature controls how random the model is. Use a low temperature (0.0 to 0.3) for factual
answers and JSON. Use a higher temperature for creative writing.

## Ticketdesk team rules (private: no public model knows these)

Refunds above 75 dollars need approval from a team lead. Refunds of 75 dollars or less can be
issued by any support agent.

The on-call engineer for billing outages rotates every Tuesday. The escalation channel is named
amber-billing.

Free plan customers get a first reply within 48 hours. Pro plan customers get a first reply
within 6 hours.

Deleted accounts can be restored for 21 days. After that the data is purged and cannot be recovered.
