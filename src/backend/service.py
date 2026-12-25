from .schemas import BackendResult


def ask(question: str) -> BackendResult:
    """Answer a farming question. FAKE for now: real data and model come later."""
    question = question.strip()

    if not question:
        return {
            "status": "invalid_input",
            "answer": "Please type a farming question.",
            "warning": None,
            "source": None,
        }

    return {
        "status": "ok",
        "answer": f"[TEST ANSWER] You asked: {question}",
        "warning": "This is a test warning.",
        "source": "Example source, https://example.com",
    }