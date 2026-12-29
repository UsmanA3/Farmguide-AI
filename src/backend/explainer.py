"""Asks the AI model to explain facts from the guide in simple words."""

import logging
import re

from .safety import check_safety

PROMPT = """Answer the farmer's question using ONLY the facts below.
Use simple English and at most 4 short sentences.
Do not add numbers, dates or product names that are not in the facts.
If the facts do not answer the question, say so.

FACTS
{facts}

QUESTION
{question}"""


def clean_model_reply(text: str) -> str | None:
    """Remove model thinking and drop empty or unsafe replies."""
    # Some models show their thinking first. Farmers should not see it.
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    if not text or "<think>" in text or check_safety(text):
        return None
    return text


def explain(question: str, facts: str) -> str | None:
    """Return the model's explanation, or None if there isn't a usable one."""
    try:
        from src.model_connector import ask_model

        text = ask_model(PROMPT.format(facts=facts, question=question))
    except Exception:
        logging.exception("The model could not be used. Showing guide facts only.")
        return None

    return clean_model_reply(text)


def chat(question: str) -> str | None:
    """Return a general conversational reply, or None if unavailable."""
    try:
        from src.model_connector import CHAT_SYSTEM_PROMPT, ask_model

        text = ask_model(
            question,
            max_tokens=400,
            system_prompt=CHAT_SYSTEM_PROMPT,
        )
    except Exception:
        logging.exception("The model could not be used for general chat.")
        return None

    return clean_model_reply(text)
