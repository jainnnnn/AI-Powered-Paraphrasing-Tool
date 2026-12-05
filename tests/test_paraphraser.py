
import sys
from pathlib import Path

# Make the project root accessible
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.preprocessing import clean_text, validate_input


def test_clean_text():
    text = "  Artificial   Intelligence   is useful.  "
    result = clean_text(text)

    assert result == "Artificial Intelligence is useful."


def test_empty_text():
    try:
        clean_text("")
        assert False, "Empty text should raise an error."
    except ValueError:
        assert True


def test_whitespace_text():
    try:
        clean_text("     ")
        assert False, "Whitespace-only text should raise an error."
    except ValueError:
        assert True


def test_validate_input():
    assert validate_input("Hello world!") is True


if __name__ == "__main__":
    test_clean_text()
    test_empty_text()
    test_whitespace_text()
    test_validate_input()

    print("All preprocessing tests passed!")
