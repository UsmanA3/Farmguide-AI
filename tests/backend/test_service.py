from src.backend import ask

FIELDS = {"status", "answer", "warning", "source"}


def test_result_has_the_agreed_fields():
    result = ask("What is eating my maize leaves?")
    assert set(result) == FIELDS
    assert result["status"] == "ok"


def test_empty_question_is_invalid_input():
    result = ask("   ")
    assert set(result) == FIELDS
    assert result["status"] == "invalid_input"
    assert result["source"] is None