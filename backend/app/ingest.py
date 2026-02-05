import glob
import os

from psycopg2.extras import execute_values

from .chunking import chunk_text
from .config import get_settings
from .db import get_conn, init_db, to_vector_literal
from .embeddings import embed


def ingest() -> dict:
    init_db()
    settings = get_settings()
    paths = sorted(glob.glob(os.path.join(settings.data_dir, "*.txt")))

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE chunks RESTART IDENTITY")

            total_chunks = 0
            for path in paths:
                source = os.path.splitext(os.path.basename(path))[0]
                with open(path, encoding="utf-8") as fh:
                    chunks = chunk_text(fh.read())
                if not chunks:
                    continue

                vectors = embed(chunks)
                execute_values(
                    cur,
                    "INSERT INTO chunks (source, content, embedding) VALUES %s",
                    [(source, content, to_vector_literal(v)) for content, v in zip(chunks, vectors)],
                    template="(%s, %s, %s::vector)",
                )
                total_chunks += len(chunks)

        conn.commit()
    finally:
        conn.close()

    return {"files": len(paths), "chunks": total_chunks}
