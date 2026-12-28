import logging
from functools import wraps

from .explainer import explain
from .retriever import find_crops, find_missing_crops, get_facts, search
from .safety import check_safety
from .schemas import BackendResult

# Messages from the product document, sections 5.1 to 5.3.
NO_ANSWER = (
    "We could not find sufficient information to answer this question reliably. "
    "Please try rephrasing your question or provide more details."
)
NO_RECOMMENDATION = (
    "We cannot provide a reliable recommendation with the information supplied. "
    "Please check your inputs or provide additional farming details."
)
NO_CALENDAR = (
    "Planting information for this crop and location is currently unavailable. "
    "Please try another location or consult a local agricultural extension officer."
)
ERROR = "Something went wrong while processing your request. Please try again."

COVERAGE = (
    "This is general guidance for northern Nigeria. "
    "Please confirm it with a local extension officer."
)

# The sources are about northern Nigeria, so other states get "no result".
COVERED_STATES = {
    "Adamawa", "Bauchi", "Benue", "Borno", "FCT Abuja", "Gombe", "Jigawa",
    "Kaduna", "Kano", "Katsina", "Kebbi", "Kogi", "Kwara", "Nasarawa", "Niger",
    "Plateau", "Sokoto", "Taraba", "Yobe", "Zamfara",
}

LABELS = {
    "planting_window": "When to plant",
    "spacing_seed_rate": "Spacing and seed rate",
    "fertilizer": "Fertilizer",
    "harvest_window": "When to harvest",
    "soil": "Soil and climate",
    "season": "Season",
    "pests": "Pests and diseases",
    "yield": "Expected yield",
}


def _guide() -> list[dict]:
    from .data_loader import load_guide

    return load_guide()


def _reply(status, answer, warning=None, source=None) -> BackendResult:
    return {"status": status, "answer": answer, "warning": warning, "source": source}


def _handle_errors(function):
    """If the function crashes, log the reason and return a friendly message."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except Exception:
            logging.exception("%s failed", function.__name__)
            return _reply("error", ERROR)

    return wrapper


def _facts_text(crop: str, facts: dict) -> str:
    """Turn guide facts into readable text."""
    lines = [f"**{crop}**"]
    for field, value in facts.items():
        if isinstance(value, dict):  # planting dates, one per zone
            value = "".join(f"\n    - {zone}: {text}" for zone, text in value.items())
        lines.append(f"- **{LABELS[field]}:** {value}")
    return "\n".join(lines)


def _source(entry: dict) -> str:
    source = entry.get("source")
    if isinstance(source, dict):
        source_parts = [
            source.get("title"),
            source.get("authors"),
            source.get("publisher"),
            str(source["year"]) if source.get("year") is not None else None,
        ]
        source_text = ", ".join(str(part) for part in source_parts if part)
    else:
        source_text = str(source) if source else ""

    page = entry.get("source_page")
    if not page:
        source_pages = entry.get("source_pages")
        if isinstance(source_pages, dict):
            page = "; ".join(
                f"{field}: {value}" for field, value in source_pages.items()
                if value
            )
        elif isinstance(source_pages, str):
            page = source_pages

    url = entry.get("source_url")
    if not url and isinstance(source, dict):
        url = source.get("url")

    parts = [source_text, str(page) if page else "", str(url) if url else ""]
    return " | ".join(part for part in parts if part)


def _answer_from(results: list[dict], question: str = "", notes=()) -> BackendResult:
    """Build an "ok" reply. With a question, the model adds an explanation."""
    text = "\n\n".join(_facts_text(r["entry"]["crop"], r["facts"]) for r in results)
    explanation = explain(question, text) if question else None
    if explanation:
        text = f"{explanation}\n\n**From the guide**\n\n{text}"

    warnings = [COVERAGE, *notes]
    for r in results:
        note = r["entry"].get("safety_note")
        if "pests" in r["facts"] and note and note not in warnings:
            warnings.append(note)

    source = "\n".join(_source(r["entry"]) for r in results)
    return _reply("ok", text, " ".join(warnings), source or None)


@_handle_errors
def ask(question: str) -> BackendResult:
    """Ask tab: answer a farming question from the guide."""
    question = (question or "").strip()
    if not question:
        return _reply("invalid_input", "Please type a farming question.")

    refusal = check_safety(question)
    if refusal:
        return _reply("refused", refusal)

    guide = _guide()
    missing = find_missing_crops(question, guide)
    if missing:
        names = " or ".join(missing)
        return _reply("no_result", f"Our guide has no information on {names} yet. {NO_ANSWER}")

    results = search(question, guide)
    if not results:
        return _reply("no_result", NO_ANSWER)
    return _answer_from(results, question)


@_handle_errors
def recommend_crop(state: str, soil_type: str = "", season: str = "") -> BackendResult:
    """Crop & Fertilizer tab: crops to consider for a location."""
    if not state:
        return _reply("invalid_input", "Please select your state.")
    if state not in COVERED_STATES:
        return _reply("no_result", NO_RECOMMENDATION)

    entries = _guide()
    notes = []
    if season:  # "Rainy season" and "rainy" both work
        word = season.lower().split()[0]
        entries = [e for e in entries if word in e.get("season", "").lower()]
    if soil_type:
        matches = [e for e in entries if soil_type.lower() in e.get("soil", "").lower()]
        if matches:
            entries = matches
        else:
            notes.append(f"The guide does not say which crops suit {soil_type.lower()} soil.")

    results = [
        {"entry": e, "facts": get_facts(e, ["soil", "season", "yield"])} for e in entries
    ]
    results = [r for r in results if r["facts"]]
    if not results:
        return _reply("no_result", NO_RECOMMENDATION)

    reply = _answer_from(results, notes=notes)
    reply["answer"] = f"Crops to consider in {state}:\n\n{reply['answer']}"
    return reply


@_handle_errors
def recommend_fertilizer(
    crop: str, state: str, soil: str = "", stage: str = ""
) -> BackendResult:
    """Crop & Fertilizer tab: fertilizer guidance for one crop."""
    if not crop or not state:
        return _reply("invalid_input", "Please select both a crop and a state.")

    entries = find_crops(crop, _guide()) if state in COVERED_STATES else []
    facts = get_facts(entries[0], ["fertilizer"]) if entries else {}
    if not facts:
        return _reply("no_result", NO_RECOMMENDATION)

    notes = []
    if soil or stage:
        notes.append("This advice is not adjusted for your soil or farming stage.")
    question = f"What fertilizer does {crop} need, and when should I apply it?"
    return _answer_from([{"entry": entries[0], "facts": facts}], question, notes)


@_handle_errors
def get_calendar(crop: str, state: str) -> BackendResult:
    """Planting Calendar tab: activities in the order they happen."""
    if not crop:
        return _reply("invalid_input", "Please select a crop.")
    if not state:
        return _reply("invalid_input", "Please select your state.")

    entries = find_crops(crop, _guide()) if state in COVERED_STATES else []
    fields = ["planting_window", "spacing_seed_rate", "fertilizer", "harvest_window"]
    facts = get_facts(entries[0], fields) if entries else {}
    if "planting_window" not in facts:
        return _reply("no_result", NO_CALENDAR)

    notes = [f"Ask your extension officer which zone your part of {state} is in."]
    return _answer_from([{"entry": entries[0], "facts": facts}], notes=notes)
