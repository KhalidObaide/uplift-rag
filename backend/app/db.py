import psycopg2

from .config import get_settings


def get_conn():
    return psycopg2.connect(get_settings().database_url)


def to_vector_literal(vec: list[float]) -> str:
    return "[" + ",".join(repr(float(x)) for x in vec) + "]"


def init_db() -> None:
    settings = get_settings()
    conn = psycopg2.connect(settings.database_url)
    try:
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute("CREATE EXTENSION IF NOT EXISTS vector")
            cur.execute(
                f"""
                CREATE TABLE IF NOT EXISTS chunks (
                    id        BIGSERIAL PRIMARY KEY,
                    source    TEXT NOT NULL,
                    content   TEXT NOT NULL,
                    embedding vector({settings.embedding_dim}) NOT NULL
                )
                """
            )
            cur.execute(
                """
                CREATE INDEX IF NOT EXISTS chunks_embedding_idx
                ON chunks USING hnsw (embedding vector_cosine_ops)
                """
            )
    finally:
        conn.close()
