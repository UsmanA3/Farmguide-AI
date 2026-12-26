import re

from .safety import has_word

NOT_STATED = "not stated in source"

# Guide field -> words in a question that point to it.
# "plant" also matches "plants" and "planting".
TOPICS = {
    "planting_window": ["plant", "sow", "calendar"],
    "harvest_window": ["harvest", "matur", "storage", "store", "ready"],
    "soil": ["soil", "rain", "climate", "temperature", "sandy", "loam", "clay"],
    "season": ["season"],
    "spacing_seed_rate": ["spacing", "space", "apart", "distance", "seed"],
    "fertilizer": ["fertili", "npk", "urea", "manure", "nitrogen"],
    "pests": [
        "pest", "insect", "worm", "armyworm", "hole", "disease", "eating",
        "attack", "striga", "weed", "weevil", "borer",
    ],
    "yield": ["yield", "tonne", "how many bags"],
}


# Crops farmers may ask about, so we can say clearly when one isn't covered.
KNOWN_CROPS = [
    "maize", "rice", "sorghum", "millet", "groundnut", "cowpea", "tomato",
    "soybean", "cassava", "yam", "pepper", "onion", "cocoa", "oil palm",
    "wheat", "cotton", "sesame", "sugarcane", "potato", "plantain", "banana",
]


def _names(entry: dict) -> list[str]:
    return [entry["crop"], *entry.get("other_names", [])]


def _mentions(text: str, name: str) -> bool:
    return bool(re.search(rf"\b{re.escape(name.lower())}(s|es)?\b", text))


def find_crops(question: str, guide: list[dict]) -> list[dict]:
    """Return the guide entries for every crop named in the question."""
    text = question.lower()
    return [e for e in guide if any(_mentions(text, n) for n in _names(e))]


def find_missing_crops(question: str, guide: list[dict]) -> list[str]:
    """Return crops named in the question that the guide doesn't cover."""
    text = question.lower()
    covered = {name.lower() for entry in guide for name in _names(entry)}
    return [c for c in KNOWN_CROPS if c not in covered and _mentions(text, c)]


def find_topics(question: str) -> list[str]:
    """Return the guide fields the question is about."""
    text = question.lower()
    return [field for field, words in TOPICS.items() if has_word(text, words)]


def get_facts(entry: dict, fields: list[str]) -> dict:
    """Return the chosen fields, leaving out anything the source doesn't state."""
    return {
        field: entry[field]
        for field in fields
        if entry.get(field) and entry[field] != NOT_STATED
    }


def search(question: str, guide: list[dict]) -> list[dict]:
    """Find the facts that match a question: one result per crop."""
    fields = find_topics(question) or list(TOPICS)
    results = []
    for entry in find_crops(question, guide):
        facts = get_facts(entry, fields)
        if facts:
            results.append({"entry": entry, "facts": facts})
    return results
