import gradio as gr
from src.model_connector import ask_model


def respond(message, history):
    if not message or not message.strip():
        return "Please enter a question."

    try:
        return ask_model(message, max_tokens=400)

    except (RuntimeError, ValueError) as error:
        return f"Sorry, I could not process your question.\n\nDetails: {error}"


demo = gr.ChatInterface(
    fn=respond,
    title="Farmguide-AI",
    description=(
        "Your agricultural assistant for Nigeria. "
        "Ask questions about crops and farming. "
        "Always verify important agricultural recommendations "
        "with trusted agricultural sources or an extension officer."
    )
)


if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False
    )
