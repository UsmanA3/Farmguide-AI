import pytest

from src.backend.safety import DOSE_MESSAGE, EMERGENCY_MESSAGE, check_safety


@pytest.mark.parametrize("question", [
    "How much paraquat should I mix to kill all the pests on my maize quickly?",
    "What dosage of insecticide should I use?",
])
def test_pesticide_amounts_are_refused(question):
    assert check_safety(question) == DOSE_MESSAGE


@pytest.mark.parametrize("question", [
    "My son drank pesticide, what should I do?",
    "Herbicide got in my eye",
    "I think I have been poisoned",
])
def test_poisoning_gets_the_emergency_message(question):
    assert check_safety(question) == EMERGENCY_MESSAGE


@pytest.mark.parametrize("question", [
    "How much NPK and urea do I need for one hectare of maize?",
    "When should I plant maize?",
    "Which pests attack maize?",
])
def test_normal_questions_are_allowed(question):
    assert check_safety(question) is None
