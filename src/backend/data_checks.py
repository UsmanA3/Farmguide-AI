REQUIRED_KEYS = [
    "crop",
    "other_names",
    "planting_window",
    "harvest_window",
    "soil",
    "season",
    "fertilizer",
    "pests",
    "safety_note",
    "source",
    "source_url",
    "source_page",
]


def check_entry(entry):
    """Return a list of problems. An empty list means the entry is fine."""

    problems = []

    if not isinstance(entry, dict):
        return ["Entry must be a dictionary."]

    for key in REQUIRED_KEYS:
        if key not in entry:
            problems.append(f"Missing required key: {key}")
            continue

        value = entry[key]

        if value is None or value == "":
            problems.append(f"Empty required value: {key}")
        elif isinstance(value, str) and not value.strip():
            problems.append(f"Empty required value: {key}")
        elif isinstance(value, (list, dict)) and not value:
            problems.append(f"Empty required value: {key}")

    if "source_url" in entry:
        url = entry["source_url"]

        if not isinstance(url, str) or not url.startswith("http"):
            problems.append("Invalid source_url: link must start with http.")

    return problems