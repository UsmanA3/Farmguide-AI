"""
Farmguide-AI application entry point.

Builds the Gradio interface from src/interface.py. Backend and model
integration lives in src/services.py.
"""

from src.interface import build_interface


def main():
    build_interface().launch()


if __name__ == "__main__":
    main()
