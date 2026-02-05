from app.benchmark import BENCHMARK


def test_every_item_has_question_and_reference():
    for item in BENCHMARK:
        assert item["question"].strip()
        assert item["reference"].strip()


def test_questions_are_unique():
    questions = [item["question"] for item in BENCHMARK]
    assert len(questions) == len(set(questions))
