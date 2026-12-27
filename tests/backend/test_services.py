import pytest

from src import services
from src.backend import service

NOT_ADJUSTED = "not adjusted for your soil or farming stage"


@pytest.fixture(autouse=True)
def no_model(monkeypatch):
    monkeypatch.setattr(service, "explain", lambda question, facts: None)


def test_season_changes_the_crop_recommendation():
    advice = services.get_crop_fertilizer_advice
    assert "Maize" in advice("Kano", "", "Not sure", season="Rainy season")
    assert "Maize" not in advice("Kano", "", "Not sure", season="Dry season")


def test_farming_stage_reaches_the_fertilizer_guidance():
    text = services.get_crop_fertilizer_advice("Kano", "Maize", "Not sure", stage="Flowering")
    assert NOT_ADJUSTED in text


def test_not_sure_is_treated_as_not_given():
    text = services.get_crop_fertilizer_advice(
        "Kano", "Maize", "Not sure", "Not sure", "Not sure"
    )
    assert NOT_ADJUSTED not in text


def test_the_current_screen_still_works_without_the_new_fields():
    assert "Maize" in services.get_crop_fertilizer_advice("Kano", "", "Not sure")