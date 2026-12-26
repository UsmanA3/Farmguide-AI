"""Service layer used by the Gradio frontend.

Calls the backend and turns each result into text for the screen.
"""

from src.backend import ask, get_calendar, recommend_crop, recommend_fertilizer


def to_text(result: dict) -> str:
    """Join the answer, warning and source into one message."""
    parts = [result["answer"]]
    if result["warning"]:
        parts.append(f"**Please note:** {result['warning']}")
    if result["source"]:
        parts.append(f"**Source:** {result['source']}")
    return "\n\n".join(parts)


def get_answer(question: str) -> str:
    """Answer a general agricultural question."""
    return to_text(ask(question))


def get_crop_fertilizer_advice(state: str, crop: str, soil: str) -> str:
    """With a crop: fertilizer guidance. Without one: crop recommendations."""
    soil = "" if soil == "Not sure" else soil
    if crop:
        return to_text(recommend_fertilizer(crop, state, soil))
    return to_text(recommend_crop(state, soil))


def get_planting_schedule(state: str, crop: str) -> str:
    """Return planting period and farming activity schedule."""
    return to_text(get_calendar(crop, state))
