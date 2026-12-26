"""Gradio interface for Farmguide-AI: Ask, Crop & Fertilizer, Planting Calendar."""

import gradio as gr

from src import services

NIGERIAN_STATES = [
    "Abia", "Adamawa", "Akwa Ibom", "Anambra", "Bauchi", "Bayelsa", "Benue",
    "Borno", "Cross River", "Delta", "Ebonyi", "Edo", "Ekiti", "Enugu",
    "FCT Abuja", "Gombe", "Imo", "Jigawa", "Kaduna", "Kano", "Katsina",
    "Kebbi", "Kogi", "Kwara", "Lagos", "Nasarawa", "Niger", "Ogun", "Ondo",
    "Osun", "Oyo", "Plateau", "Rivers", "Sokoto", "Taraba", "Yobe", "Zamfara",
]
CROPS = [
    "Maize", "Rice", "Sorghum", "Millet", "Cassava", "Yam", "Cowpea",
    "Groundnut", "Soybean", "Tomato", "Pepper", "Onion", "Cocoa", "Oil palm",
]
SOILS = ["Sandy", "Loamy", "Clay", "Not sure"]

DISCLAIMER = (
    "Guidance is general and may be wrong. It does not replace an agricultural "
    "extension officer or a soil test. For poisoning or chemical exposure, "
    "seek urgent medical help."
)
ERROR_MSG = "Something went wrong. Please try again."


def ask(question, history):
    """Chat handler: validate input, call the service, handle errors."""
    if not question or not question.strip():
        return "Please type a farming question."
    try:
        return services.get_answer(question.strip())
    except Exception:
        return ERROR_MSG


def crop_fertilizer(state, crop, soil):
    if not state:
        return "Please select your state."
    try:
        return services.get_crop_fertilizer_advice(state, crop or "", soil)
    except Exception:
        return ERROR_MSG


def planting_calendar(state, crop):
    if not state or not crop:
        return "Please select both a state and a crop."
    try:
        return services.get_planting_schedule(state, crop)
    except Exception:
        return ERROR_MSG


def build_interface():
    with gr.Blocks(title="Farmguide-AI") as demo:
        gr.Markdown("# Farmguide-AI\nFarming guidance for Nigerian farmers.")
        gr.Markdown(f"*{DISCLAIMER}*")

        with gr.Tab("Ask"):
            gr.ChatInterface(
                fn=ask,
                examples=[
                    "When should I plant maize?",
                    "How do I improve sandy soil?",
                ],
            )

        with gr.Tab("Crop & Fertilizer"):
            state = gr.Dropdown(NIGERIAN_STATES, label="State")
            crop = gr.Dropdown(CROPS, label="Crop (optional)")
            soil = gr.Radio(SOILS, value="Not sure", label="Soil type")
            btn = gr.Button("Get advice", variant="primary")
            out = gr.Markdown()
            btn.click(crop_fertilizer, [state, crop, soil], out)

        with gr.Tab("Planting Calendar"):
            p_state = gr.Dropdown(NIGERIAN_STATES, label="State")
            p_crop = gr.Dropdown(CROPS, label="Crop")
            p_btn = gr.Button("Show schedule", variant="primary")
            p_out = gr.Markdown()
            p_btn.click(planting_calendar, [p_state, p_crop], p_out)

    return demo
