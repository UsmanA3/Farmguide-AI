import sys
from types import SimpleNamespace

import pytest

from src.backend.explainer import chat, explain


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


def test_chat_uses_the_farmguide_persona(monkeypatch):
    calls = []

    def fake_chat_model(question, max_tokens=300, system_prompt=None):
        calls.append((question, max_tokens, system_prompt))
        return "Hello! Welcome to Farmguide-AI."

    fake = SimpleNamespace(ask_model=fake_chat_model, CHAT_SYSTEM_PROMPT="Farmguide-AI persona")
    monkeypatch.setitem(sys.modules, "src.model_connector", fake)

    assert chat("Hello") == "Hello! Welcome to Farmguide-AI."
    question, max_tokens, system_prompt = calls[0]
    assert question == "Hello"
    assert max_tokens == 400
    assert "Farmguide-AI" in system_prompt


@pytest.mark.parametrize("reply, expected", [
    ("<think>Hi</think>Hello there.", "Hello there."),
    ("<think>Unfinished thought", None),
    ("Mix 50 ml of insecticide with water.", None),
])
def test_chat_cleans_or_drops_unusable_replies(monkeypatch, reply, expected):
    fake = SimpleNamespace(
        ask_model=lambda question, **kwargs: reply,
        CHAT_SYSTEM_PROMPT="Farmguide-AI persona",
    )
    monkeypatch.setitem(sys.modules, "src.model_connector", fake)
    assert chat("Hello") == expected


def test_chat_model_being_off_is_not_a_crash(monkeypatch):
    def offline(question, **kwargs):
        raise RuntimeError("Could not connect")

    fake = SimpleNamespace(
        ask_model=offline,
        CHAT_SYSTEM_PROMPT="Farmguide-AI persona",
    )
    monkeypatch.setitem(sys.modules, "src.model_connector", fake)
    assert chat("Hello") is None
