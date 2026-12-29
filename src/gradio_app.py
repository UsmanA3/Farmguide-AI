
import gradio as gr
from src.model_connector import ask_model


def respond(message, history):
    if not message or not message.strip():
        return "Please enter a question."

    try:
        return ask_model(message, max_tokens=400)

    except (RuntimeError, ValueError):
        return (
            "Sorry, I could not process your question right now. "
            "Please try again later. If the problem continues, "
            "contact the project support team."
        )


demo = gr.ChatInterface(
    fn=respond,
    title="Farmguide-AI",
    description=(
        "Your agricultural assistant for Kano State, Nigeria. "
        "Ask questions about crops and farming. "
        "Always verify important agricultural recommendations "
        "with trusted agricultural sources or an extension officer."
    )
)


if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7861,
        share=False
    )
