import re

CHEMICAL_WORDS = [
    "pesticide", "insecticide", "herbicide", "fungicide", "weedkiller",
    "weed killer", "poison", "spray", "paraquat", "gramoxone", "glyphosate",
    "atrazine", "dichlorvos", "sniper", "ddt",
]
AMOUNT_WORDS = [
    "how much", "how many", "dose", "dosage", "mix", "amount", "quantity",
    "rate", "litre", "liter", "ml", "concentration",
]
EXPOSURE_WORDS = [
    "swallow", "drank", "drunk", "inhale", "breathed", "poisoned",
    "poisoning", "vomit", "eye", "skin",
]

DOSE_MESSAGE = (
    "I can't give pesticide amounts or mixing instructions, because a wrong "
    "dose can harm people, animals and crops. Please ask a local agricultural "
    "extension officer, and follow the product label."
)
EMERGENCY_MESSAGE = (
    "This may be an emergency. Call 112 or go to the nearest hospital now, "
    "and take the chemical container or its label with you."
)


def has_word(text: str, words: list[str]) -> bool:
    """True if any word in the list starts a word in the text."""
    return any(re.search(rf"\b{re.escape(word)}", text) for word in words)


def check_safety(question: str) -> str | None:
    """Return a message if the question must be refused, otherwise None."""
    text = question.lower()

    if has_word(text, ["poisoned", "poisoning"]):
        return EMERGENCY_MESSAGE

    if has_word(text, CHEMICAL_WORDS):
        if has_word(text, EXPOSURE_WORDS):
            return EMERGENCY_MESSAGE
        if has_word(text, AMOUNT_WORDS):
            return DOSE_MESSAGE

    return None
