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


def get_crop_fertilizer_advice(
    state: str, crop: str, soil: str, season: str = "", stage: str = ""
) -> str:
    """With a crop: fertilizer guidance. Without one: crop recommendations.

    season is used for crop recommendations, stage for fertilizer guidance.
    """
    soil, season, stage = (
        "" if value == "Not sure" else value for value in (soil, season, stage)
    )
    if crop:
        return to_text(recommend_fertilizer(crop, state, soil, stage))
    return to_text(recommend_crop(state, soil, season))


def get_planting_schedule(state: str, crop: str) -> str:
    """Return planting period and farming activity schedule."""
    return to_text(get_calendar(crop, state))
