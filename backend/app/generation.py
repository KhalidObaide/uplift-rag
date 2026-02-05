from .llm import chat
from .retrieval import retrieve

_IDK = "I don't know."

_CLOSED_SYSTEM = (
    "Answer the question in one short sentence. "
    f'If you do not know the answer, reply exactly with "{_IDK}"'
)

_OPEN_SYSTEM = (
    "Answer the question in one short sentence using ONLY the provided context. "
    f'If the context does not contain the answer, reply exactly with "{_IDK}"'
)


def answer_closed_book(question: str) -> str:
    return chat(_CLOSED_SYSTEM, question)


def answer_open_book(question: str) -> tuple[str, list[dict]]:
    chunks = retrieve(question)
    context = "\n\n".join(f"[{c['source']}]\n{c['content']}" for c in chunks)
    user = f"Context:\n{context}\n\nQuestion: {question}"
    return chat(_OPEN_SYSTEM, user), chunks
