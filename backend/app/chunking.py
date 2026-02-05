import tiktoken

from .config import get_settings

_enc = tiktoken.get_encoding("cl100k_base")


def chunk_text(text: str, chunk_tokens: int | None = None, overlap: int | None = None) -> list[str]:
    settings = get_settings()
    chunk_tokens = chunk_tokens or settings.chunk_tokens
    overlap = overlap or settings.chunk_overlap
    step = chunk_tokens - overlap

    tokens = _enc.encode(text)
    chunks: list[str] = []
    for start in range(0, len(tokens), step):
        piece = _enc.decode(tokens[start : start + chunk_tokens]).strip()
        if piece:
            chunks.append(piece)
    return chunks
