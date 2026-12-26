from src.backend.retriever import search

GUIDE = [
    {
        "crop": "Maize",
        "other_names": ["corn"],
        "planting_window": {"Sudan savanna": "July"},
        "spacing_seed_rate": "75 x 50 cm",
        "fertilizer": "Two doses",
        "pests": "Fall armyworm",
        "soil": "not stated in source",
    },
    {"crop": "Rice", "pests": "Stem borers"},
]


def facts_for(question):
    results = search(question, GUIDE)
    return {r["entry"]["crop"]: r["facts"] for r in results}


def test_finds_the_right_topic():
    assert facts_for("Which pests attack maize?") == {
        "Maize": {"pests": "Fall armyworm"}
    }


def test_other_names_work():
    assert "Maize" in facts_for("What spacing should I use for corn?")


def test_two_crops_give_two_results():
    assert set(facts_for("Which pests attack maize and rice?")) == {"Maize", "Rice"}


def test_unknown_crop_finds_nothing():
    assert facts_for("How do I grow cocoa in Kano?") == {}


def test_missing_information_is_not_returned():
    assert facts_for("What soil does maize need?") == {}
