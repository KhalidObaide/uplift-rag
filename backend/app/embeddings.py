from .config import get_settings
from .llm import client

_BATCH_SIZE = 100


def embed(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []

    model = get_settings().embedding_model
    vectors: list[list[float]] = []
    for i in range(0, len(texts), _BATCH_SIZE):
        resp = client().embeddings.create(model=model, input=texts[i : i + _BATCH_SIZE])
        vectors.extend(item.embedding for item in resp.data)
    return vectors


def embed_one(text: str) -> list[float]:
    return embed([text])[0]
