import pytest
from pydantic import ValidationError

from reading_path_agent.models import ReadingPathRequest


def test_valid_reading_path_request() -> None:
    request = ReadingPathRequest(
        goal="Understand the development of modern cities.",
        prior_knowledge="General knowledge of world history.",
        preferred_languages=[
            "Chinese",
            "English",
        ],
        difficulty="intermediate",
        weekly_hours=5,
        duration_weeks=8,
    )

    assert request.weekly_hours == 5
    assert request.duration_weeks == 8


def test_goal_must_be_long_enough() -> None:
    with pytest.raises(ValidationError):
        ReadingPathRequest(
            goal="Cities",
            preferred_languages=["English"],
            difficulty="introductory",
            weekly_hours=4,
            duration_weeks=6,
        )


def test_weekly_hours_must_be_positive() -> None:
    with pytest.raises(ValidationError):
        ReadingPathRequest(
            goal="Understand modern urban development.",
            preferred_languages=["English"],
            difficulty="intermediate",
            weekly_hours=0,
            duration_weeks=6,
        )


def test_duration_weeks_must_be_positive() -> None:
    with pytest.raises(ValidationError):
        ReadingPathRequest(
            goal="Understand modern urban development.",
            preferred_languages=["English"],
            difficulty="intermediate",
            weekly_hours=4,
            duration_weeks=0,
        )


def test_language_must_be_supported() -> None:
    with pytest.raises(ValidationError):
        ReadingPathRequest(
            goal="Understand modern urban development.",
            preferred_languages=["French"],
            difficulty="intermediate",
            weekly_hours=4,
            duration_weeks=6,
        )