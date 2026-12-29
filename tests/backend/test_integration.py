"""Checks ask() and the other functions together with the real crop guide."""

import pytest

from src.backend import ask, get_calendar, recommend_crop, recommend_fertilizer, service
from src.backend.data_checks import check_entry
from src.backend.data_loader import load_guide


@pytest.fixture(autouse=True)
def no_model(monkeypatch):
    """The AI model isn't available in automated tests."""
    monkeypatch.setattr(service, "explain", lambda question, facts: None)
    monkeypatch.setattr(service, "chat", lambda question: "General chat reply.")


def test_every_guide_entry_is_valid():
    guide = load_guide()
    assert guide
    for entry in guide:
        assert check_entry(entry) == [], entry.get("crop")


def test_ask_returns_retrieved_facts_with_their_source():
    result = ask("When should I plant maize?")
    assert result["status"] == "ok"
    assert "Sudan savanna" in result["answer"]
    assert "Fall armyworm" not in result["answer"]  # only the matching topic
    assert "https://www.iita.org" in result["source"]


def test_ask_runs_the_safety_check_before_searching():
    result = ask("How much paraquat should I mix to kill the pests on my maize?")
    assert result["status"] == "refused"
    assert "armyworm" not in result["answer"].lower()


def test_ask_falls_back_to_chat_for_unsupported_crops():
    result = ask("How do I grow cocoa in Kano?")
    assert result["status"] == "ok"
    assert result["answer"] == "General chat reply."
    assert result["source"] is None


def test_the_other_tabs_work_with_the_real_guide():
    assert recommend_crop("Kano")["status"] == "ok"
    assert recommend_fertilizer("Maize", "Kano")["status"] == "ok"
    assert get_calendar("Maize", "Kano")["status"] == "ok"
