from app.chunking import chunk_text


def test_empty_text_yields_no_chunks():
    assert chunk_text("") == []
    assert chunk_text("   \n\t ") == []


def test_short_text_is_a_single_chunk():
    assert chunk_text("Léon Marchand won four gold medals.") == [
        "Léon Marchand won four gold medals."
    ]


def test_long_text_splits_with_overlap():
    text = " ".join(f"word{i}" for i in range(400))
    chunks = chunk_text(text, chunk_tokens=100, overlap=20)

    assert len(chunks) > 1
    assert all(chunks)

    # Distinct tokens mean a shared word only appears via the overlap window.
    assert set(chunks[0].split()) & set(chunks[1].split())
