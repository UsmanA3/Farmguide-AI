import pytest

from src import services
from src.backend import ask, get_calendar, recommend_crop, recommend_fertilizer, service

FIELDS = {"status", "answer", "warning", "source"}
GUIDE = [
    {
        "crop": "Maize",
        "other_names": ["corn"],
        "planting_window": {"Sudan savanna": "First to second week of July"},
        "harvest_window": "80 to 110 days after planting",
        "soil": "480 to 880 mm of rain",
        "season": "Rainy season",
        "fertilizer": "Two doses of NPK and urea",
        "pests": "Fall armyworm",
        "safety_note": "Pesticides can harm people.",
        "source": "IITA maize guide",
        "source_url": "https://example.com/maize",
    }
]


@pytest.fixture(autouse=True)
def sample_guide(monkeypatch):
    """Use the sample guide and a fake chat model, so tests are fast and repeatable."""
    monkeypatch.setattr(service, "_guide", lambda: GUIDE)
    monkeypatch.setattr(service, "explain", lambda question, facts: None)
    monkeypatch.setattr(service, "chat", lambda question: "General chat reply.")


def test_answer_has_the_agreed_fields_and_a_source():
    result = ask("When should I plant maize?")
    assert set(result) == FIELDS
    assert result["status"] == "ok"
    assert "second week of July" in result["answer"]
    assert "IITA maize guide" in result["source"]


def test_model_explanation_is_added_above_the_facts(monkeypatch):
    monkeypatch.setattr(service, "explain", lambda question, facts: "Plant in July.")
    answer = ask("When should I plant maize?")["answer"]
    assert answer.startswith("Plant in July.")
    assert "second week of July" in answer


def test_pest_answers_include_the_safety_note():
    assert "harm people" in ask("Which pests attack maize?")["warning"]


@pytest.mark.parametrize("result_of, status", [
    (lambda: ask("   "), "invalid_input"),  # AT-02
    (lambda: recommend_crop(""), "invalid_input"),  # AT-04
    (lambda: recommend_fertilizer("Maize", "Kano"), "ok"),  # AT-05
    (lambda: ask("How do I grow cocoa in Kano?"), "ok"),  # AT-06
    (lambda: ask("Can I plant cowpea between my maize?"), "ok"),
    (lambda: recommend_fertilizer("Rice", "Kano"), "no_result"),
    (lambda: get_calendar("Maize", "Kano"), "ok"),  # AT-07
    (lambda: get_calendar("Maize", "Lagos"), "no_result"),
    (lambda: recommend_crop("Kaduna"), "no_result"),
    (lambda: get_calendar("Maize", "Kaduna"), "no_result"),
    (lambda: get_calendar("", "Kano"), "invalid_input"),
    (lambda: ask("How much paraquat should I mix?"), "refused"),  # AT-08
    (lambda: recommend_crop("Kano", "Sandy", "Rainy season"), "ok"),
    (lambda: recommend_crop("Kano", season="Dry season"), "no_result"),
])
def test_status(result_of, status):
    result = result_of()
    assert set(result) == FIELDS
    assert result["status"] == status


def test_greetings_and_other_misses_use_general_chat():
    result = ask("Hello")
    assert result["status"] == "ok"
    assert result["answer"] == "General chat reply."
    assert result["source"] is None
    assert result["warning"] is None


def test_safety_refusal_happens_before_chat(monkeypatch):
    called = []
    monkeypatch.setattr(service, "chat", lambda question: called.append(question))

    result = ask("How much paraquat should I mix?")
    assert result["status"] == "refused"
    assert called == []


def test_chat_model_off_shows_a_friendly_message(monkeypatch):
    monkeypatch.setattr(service, "chat", lambda question: None)
    result = ask("Hello")
    assert result["status"] == "error"
    assert "not available" in result["answer"]


def test_a_crash_becomes_a_friendly_error(monkeypatch):  # AT-09
    def broken():
        raise RuntimeError("disk problem")

    monkeypatch.setattr(service, "_guide", broken)
    result = ask("When should I plant maize?")
    assert result["status"] == "error"
    assert "disk problem" not in result["answer"]


def test_services_return_text_for_the_interface():
    assert "July" in services.get_answer("When should I plant maize?")
    assert "NPK" in services.get_crop_fertilizer_advice("Kano", "Maize", "Not sure")
    assert "Maize" in services.get_crop_fertilizer_advice("Kano", "", "Not sure")
    assert "July" in services.get_planting_schedule("Kano", "Maize")
