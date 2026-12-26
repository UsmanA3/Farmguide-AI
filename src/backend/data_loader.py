
import json
from pathlib import Path


GUIDE_DIR = Path(__file__).resolve().parents[2] / "data" / "guide"


def load_guide(folder=GUIDE_DIR):
    """Load all crop guide JSON files and return them as a list."""

    entries = []

    for file_path in sorted(Path(folder).glob("*.json")):
        with file_path.open("r", encoding="utf-8") as file:
            entries.append(json.loads(file.read()))

    return entries
