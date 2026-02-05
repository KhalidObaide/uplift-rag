from .config import get_settings
from .db import get_conn, to_vector_literal
from .embeddings import embed_one


def retrieve(query: str, k: int | None = None) -> list[dict]:
    k = k or get_settings().top_k
    qvec = to_vector_literal(embed_one(query))

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT source, content
                FROM chunks
                ORDER BY embedding <=> %s::vector
                LIMIT %s
                """,
                (qvec, k),
            )
            rows = cur.fetchall()
    finally:
        conn.close()

    return [{"source": source, "content": content} for source, content in rows]
