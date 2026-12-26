import sys
from types import SimpleNamespace

import pytest

from src.backend.explainer import explain


def use_model(monkeypatch, ask_model):
    """Replace the real model with a fake one."""
    fake = SimpleNamespace(ask_model=ask_model)
    monkeypatch.setitem(sys.modules, "src.model_connector", fake)


def test_facts_and_question_are_sent_to_the_model(monkeypatch):
    prompts = []
    use_model(monkeypatch, lambda prompt: prompts.append(prompt) or "Plant in July.")
    assert explain("When do I plant?", "Plant in July") == "Plant in July."
    assert "When do I plant?" in prompts[0]
    assert "Plant in July" in prompts[0]


@pytest.mark.parametrize("reply, expected", [
    ("<think>Hmm</think>Plant in July.", "Plant in July."),
    ("<think>Hmm, let me", None),
    ("Mix 50 ml of insecticide with water.", None),
])
def test_unusable_replies_are_cleaned_or_dropped(monkeypatch, reply, expected):
    use_model(monkeypatch, lambda prompt: reply)
    assert explain("question", "facts") == expected


def test_model_being_off_is_not_a_crash(monkeypatch):
    def offline(prompt):
        raise RuntimeError("Could not connect")

    use_model(monkeypatch, offline)
    assert explain("question", "facts") is None
