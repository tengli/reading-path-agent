from typing import Literal

from pydantic import BaseModel, Field

Language = Literal[
    "Chinese",
    "English",
    "Japanese",
]

Difficulty = Literal[
    "introductory",
    "intermediate",
    "advanced",
]

BookRole = Literal[
    "foundation",
    "core",
    "case-study",
    "counterpoint",
    "advanced",
]

Confidence = Literal[
    "low",
    "medium",
    "high",
]


class ReadingPathRequest(BaseModel):
    goal: str = Field(min_length=10)
    prior_knowledge: str | None = None
    books_already_read: list[str] = Field(
        default_factory=list
    )
    preferred_languages: list[Language] = Field(
        min_length=1
    )
    difficulty: Difficulty
    weekly_hours: float = Field(gt=0)
    duration_weeks: int = Field(gt=0)
    preferences: list[str] = Field(
        default_factory=list
    )
    @property
    def total_available_hours(self) -> float:
        return self.weekly_hours * self.duration_weeks


class RecommendedBook(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    role: BookRole
    reason: str = Field(min_length=1)
    relationship_to_path: str = Field(
        min_length=1
    )
    key_questions: list[str] = Field(
        default_factory=list
    )
    estimated_hours: float = Field(gt=0)
    sources: list[str] = Field(
        default_factory=list
    )
    confidence: Confidence


class ReadingPathResponse(BaseModel):
    path_title: str = Field(min_length=1)
    goal_interpretation: str = Field(
        min_length=1
    )
    recommended_books: list[RecommendedBook] = Field(
        min_length=4,
        max_length=8,
    )
    total_estimated_hours: float = Field(gt=0)
    weekly_plan: list[str] = Field(
        min_length=1
    )
    coverage_summary: str = Field(
        min_length=1
    )
    remaining_gaps: list[str] = Field(
        default_factory=list
    )