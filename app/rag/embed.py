import os
from typing import List
from litellm import embedding


def get_embed_model() -> str:
    return os.getenv("EMBED_MODEL", "text-embedding-3-small")


def embed_texts(texts: List[str]) -> List[List[float]]:
    model = get_embed_model()
    result = embedding(model=model, input=texts)
    return result["data"][0]["embedding"] if isinstance(texts, str) else [d["embedding"] for d in result["data"]]

