"""The retrieval half of the original rag-assistant, in plain Python so you can see all of it."""
from common import cosine, embed


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    """Pieces of `size` characters; each starts `size - overlap` after the one before."""
    # TODO: return the list of chunks. Raise ValueError unless 0 <= overlap < size.
    raise SystemExit("TODO: finish chunk_text() in rag.py")


def build_index(text: str, size: int, overlap: int) -> list[dict]:
    chunks = chunk_text(text, size, overlap)
    return [{"text": c, "vector": v} for c, v in zip(chunks, embed(chunks))]


def retrieve(index: list[dict], question_vector: list[float], top_k: int) -> list[str]:
    """The top_k chunk texts closest to the question, best first."""
    # TODO: sort the index by cosine(entry["vector"], question_vector), highest first.
    raise SystemExit("TODO: finish retrieve() in rag.py")
