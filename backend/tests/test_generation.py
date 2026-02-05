from app import generation


def test_open_book_passes_retrieved_context_and_returns_chunks(monkeypatch):
    chunks = [
        {"source": "Léon_Marchand", "content": "He won four gold medals."},
        {"source": "Swimming", "content": "France dominated the pool."},
    ]
    monkeypatch.setattr(generation, "retrieve", lambda _q: chunks)

    seen = {}

    def fake_chat(system, user):
        seen["system"] = system
        seen["user"] = user
        return "Four."

    monkeypatch.setattr(generation, "chat", fake_chat)

    answer, returned = generation.answer_open_book("How many golds?")

    assert answer == "Four."
    assert returned == chunks
    assert "He won four gold medals." in seen["user"]
    assert "How many golds?" in seen["user"]
