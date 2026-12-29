from src.backend.data_loader import load_guide
from src.backend.data_checks import check_entry


def test_load_real_guide():
    entries = load_guide()

    assert any(entry["crop"] == "Maize" for entry in entries)


def test_load_empty_folder(tmp_path):
    entries = load_guide(tmp_path)

    assert entries == []


def test_check_maize_entry():
    entries = load_guide()

    maize = next(
        entry for entry in entries
        if entry["crop"] == "Maize"
    )

    assert check_entry(maize) == []


def test_entry_with_no_source():
    entries = load_guide()
    maize = next(
        entry.copy() for entry in entries
        if entry["crop"] == "Maize"
    )

    del maize["source"]

    assert len(check_entry(maize)) > 0


def test_entry_with_bad_link():
    entries = load_guide()
    maize = next(
        entry.copy() for entry in entries
        if entry["crop"] == "Maize"
    )

    maize["source_url"] = "invalid-link"

    assert len(check_entry(maize)) > 0