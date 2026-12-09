"""Step 1: a chain is a fixed pipeline: prompt -> model -> text."""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from common import get_chat_model, save

QUESTION = "In one sentence, what is an agent harness?"

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a careful research assistant. Answer clearly and honestly."),
    ("human", "{question}"),
])
# TODO: chain = prompt | model | text parser (use get_chat_model())
chain = None
if chain is None:
    raise SystemExit("TODO: build the chain in step1_chain.py")

answer = chain.invoke({"question": QUESTION})
print("Answer:", answer)
save("step1.json", {"answer": answer})
