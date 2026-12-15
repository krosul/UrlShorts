import string

from app.shortener import ALPHABET, generate_code


def test_default_length() -> None:
    assert len(generate_code()) == 7


def test_only_allowed_characters() -> None:
    assert set(generate_code(100)) <= set(ALPHABET)
    assert set(ALPHABET) <= set(string.ascii_letters + string.digits)
