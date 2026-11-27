from dataclasses import dataclass
from typing import Literal

Mood = Literal["curious", "focused", "relaxed"]
MOODS: tuple[Mood, ...] = ("curious", "focused", "relaxed")


@dataclass(frozen=True)
class Book:
    identifier: str
    title: str
    author: str
    pages: int
    mood: Mood
    topics: tuple[str, ...]
    available: bool


@dataclass(frozen=True)
class ReadingPreferences:
    mood: Mood
    favourite_topic: str
    minutes_per_day: int


@dataclass(frozen=True)
class PlanItem:
    book_id: str
    title: str
    author: str
    score: int
    estimated_days: int


@dataclass(frozen=True)
class ReadingPlan:
    preferences: ReadingPreferences
    items: tuple[PlanItem, ...]
    total_days: int


DEFAULT_PREFERENCES = ReadingPreferences(
    mood="curious",
    favourite_topic="science",
    minutes_per_day=30,
)
