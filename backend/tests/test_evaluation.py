from app import evaluation


def test_i_dont_know_is_incorrect_without_calling_judge(monkeypatch):
    def fail(*_args, **_kwargs):
        raise AssertionError("judge should not be called for 'I don't know'")

    monkeypatch.setattr(evaluation, "chat", fail)
    assert evaluation.judge("Q", "Paris", "I don't know.") is False


def test_correct_verdict(monkeypatch):
    monkeypatch.setattr(evaluation, "chat", lambda *_a, **_k: "CORRECT")
    assert evaluation.judge("Q", "Paris", "It was Paris.") is True


def test_incorrect_verdict(monkeypatch):
    monkeypatch.setattr(evaluation, "chat", lambda *_a, **_k: "INCORRECT")
    assert evaluation.judge("Q", "Paris", "It was London.") is False
