from .benchmark import BENCHMARK
from .generation import answer_closed_book, answer_open_book
from .llm import chat

_JUDGE_SYSTEM = (
    "You grade a candidate answer against a reference answer for a question. "
    "Reply with exactly one word: CORRECT if the candidate conveys the same "
    "essential fact as the reference (ignore wording, phrasing, and extra "
    "detail), otherwise INCORRECT."
)


def judge(question: str, reference: str, candidate: str) -> bool:
    if candidate.strip().lower().startswith("i don't know"):
        return False
    verdict = chat(
        _JUDGE_SYSTEM,
        f"Question: {question}\nReference answer: {reference}\nCandidate answer: {candidate}",
    )
    return verdict.strip().upper().startswith("CORRECT")


def run_evaluation() -> dict:
    rows = []
    closed_ok = 0
    open_ok = 0

    for item in BENCHMARK:
        question, reference = item["question"], item["reference"]

        closed_answer = answer_closed_book(question)
        open_answer, chunks = answer_open_book(question)

        closed_correct = judge(question, reference, closed_answer)
        open_correct = judge(question, reference, open_answer)
        closed_ok += closed_correct
        open_ok += open_correct

        rows.append(
            {
                "question": question,
                "reference": reference,
                "closed_book": closed_answer,
                "closed_ok": closed_correct,
                "open_book": open_answer,
                "open_ok": open_correct,
                "top_source": chunks[0]["source"] if chunks else None,
                "top_score": round(chunks[0]["score"], 3) if chunks else None,
            }
        )

    n = len(BENCHMARK)
    closed_accuracy = closed_ok / n
    open_accuracy = open_ok / n
    return {
        "n": n,
        "closed_book_accuracy": closed_accuracy,
        "open_book_accuracy": open_accuracy,
        "uplift": open_accuracy - closed_accuracy,
        "rows": rows,
    }
