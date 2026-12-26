"""Placeholder service layer used by the Gradio frontend.

The Backend and AI/ML teams should replace the bodies of these three
functions (keep names, arguments and string return values) when the
real model and data lookup are ready. The frontend needs no other change.
"""


def get_answer(question: str) -> str:
    """Answer a general agricultural question."""
    return f"[Placeholder answer] You asked: {question}"


def get_crop_fertilizer_advice(state: str, crop: str, soil: str) -> str:
    """Return crop suitability and fertilizer guidance."""
    return (
        f"[Placeholder advice] State: {state}, crop: {crop or 'not chosen'}, "
        f"soil: {soil}."
    )


def get_planting_schedule(state: str, crop: str) -> str:
    """Return planting period and farming activity schedule."""
    return f"[Placeholder schedule] Planting guidance for {crop} in {state}."
