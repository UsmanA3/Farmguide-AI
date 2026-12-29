
import json
from pathlib import Path


GUIDE_DIR = Path(__file__).resolve().parents[2] / "data" / "guide"
DRAFT_DIR = Path(__file__).resolve().parents[2] / "data" / "crops"

OTHER_NAMES = {
    "maize": ["corn"],
    "rice": ["paddy"],
    "sorghum": ["guinea corn"],
    "pearl millet": ["millet"],
    "groundnut": ["peanut", "peanuts"],
    "cowpea": ["beans", "black-eyed pea"],
}


def _normalize_entry(entry):
    """Normalize legacy draft records to the guide schema."""
    entry = dict(entry)

    crop = str(entry.get("crop", "")).strip()
    if crop:
        aliases = OTHER_NAMES.get(crop.lower(), [])
        other_names = entry.get("other_names")
        if not isinstance(other_names, list):
            other_names = []
        entry["other_names"] = list(dict.fromkeys(
            [*other_names, *aliases, crop]
        ))

    planting_window = entry.get("planting_window")
    if isinstance(planting_window, list):
        entry["planting_window"] = {
            str(item.get("zone", "")).strip(): str(item.get("window", "")).strip()
            for item in planting_window
            if isinstance(item, dict)
        }

    source = entry.get("source")
    if isinstance(source, dict):
        parts = [
            source.get("title"),
            source.get("authors"),
            source.get("publisher"),
            str(source["year"]) if source.get("year") is not None else None,
        ]
        entry["source"] = ", ".join(str(part) for part in parts if part)
        if "source_url" not in entry and source.get("url"):
            entry["source_url"] = source["url"]

    if "source_page" not in entry:
        source_pages = entry.get("source_pages")
        if isinstance(source_pages, dict):
            entry["source_page"] = "; ".join(
                f"{field}: {page}" for field, page in source_pages.items()
                if page
            )
        elif isinstance(source_pages, str):
            entry["source_page"] = source_pages

    return entry


def load_guide(folder=GUIDE_DIR):
    """Load all crop guide JSON files and return them as a list."""

    entries = []
    seen_crops = set()

    for file_path in sorted(Path(folder).glob("*.json")):
        with file_path.open("r", encoding="utf-8") as file:
            entry = _normalize_entry(json.loads(file.read()))
            entries.append(entry)
            seen_crops.add(str(entry.get("crop", "")).lower())

    if Path(folder).resolve() == DRAFT_DIR.resolve():
        return entries

    if Path(folder).resolve() == GUIDE_DIR.resolve():
        for file_path in sorted(DRAFT_DIR.glob("*.json")):
            with file_path.open("r", encoding="utf-8") as file:
                entry = _normalize_entry(json.loads(file.read()))
            if str(entry.get("crop", "")).lower() not in seen_crops:
                entries.append(entry)
                seen_crops.add(str(entry.get("crop", "")).lower())

    return entries
