import os
from typing import List, Tuple
import faiss
import numpy as np


VECTOR_DIR = os.getenv("VECTOR_DIR", ".vectorstore")
INDEX_PATH = os.path.join(VECTOR_DIR, "index.faiss")
DOCS_PATH = os.path.join(VECTOR_DIR, "docs.npy")


def ensure_dir() -> None:
    os.makedirs(VECTOR_DIR, exist_ok=True)


def save_index(index: faiss.IndexFlatIP, docs: List[str]) -> None:
    ensure_dir()
    faiss.write_index(index, INDEX_PATH)
    np.save(DOCS_PATH, np.array(docs, dtype=object))


def load_index() -> Tuple[faiss.IndexFlatIP | None, List[str]]:
    if not (os.path.exists(INDEX_PATH) and os.path.exists(DOCS_PATH)):
        return None, []
    index = faiss.read_index(INDEX_PATH)
    docs = np.load(DOCS_PATH, allow_pickle=True).tolist()
    return index, docs


def build_index(embeddings: List[List[float]], docs: List[str]) -> faiss.IndexFlatIP:
    dim = len(embeddings[0]) if embeddings else 1536
    index = faiss.IndexFlatIP(dim)
    vectors = np.array(embeddings).astype("float32")
    # Normalize for cosine similarity via inner product
    faiss.normalize_L2(vectors)
    index.add(vectors)
    return index


def search(index: faiss.IndexFlatIP, query_embedding: List[float], top_k: int = 5) -> List[int]:
    vec = np.array([query_embedding], dtype="float32")
    faiss.normalize_L2(vec)
    scores, idxs = index.search(vec, top_k)
    return idxs[0].tolist()

