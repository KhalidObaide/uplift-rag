from app.db import to_vector_literal


def test_formats_as_bracketed_csv():
    assert to_vector_literal([0.1, 0.2, -0.3]) == "[0.1,0.2,-0.3]"


def test_coerces_ints_to_floats():
    assert to_vector_literal([1, 2]) == "[1.0,2.0]"


def test_empty_vector():
    assert to_vector_literal([]) == "[]"
