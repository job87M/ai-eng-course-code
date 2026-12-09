"""The retrieval half of the original rag-assistant, in plain Python so you can see all of it."""
from common import cosine, embed


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    """Pieces of `size` characters; each starts `size - overlap` after the one before."""
    if not 0 <= overlap < size:
        raise ValueError("overlap must be at least 0 and smaller than size")
    return [text[i : i + size] for i in range(0, len(text), size - overlap)]


def build_index(text: str, size: int, overlap: int) -> list[dict]:
    chunks = chunk_text(text, size, overlap)
    return [{"text": c, "vector": v} for c, v in zip(chunks, embed(chunks))]


def retrieve(index: list[dict], question_vector: list[float], top_k: int) -> list[str]:
    """The top_k chunk texts closest to the question, best first."""
    ranked = sorted(index, key=lambda e: cosine(e["vector"], question_vector), reverse=True)
    return [e["text"] for e in ranked[:top_k]]
