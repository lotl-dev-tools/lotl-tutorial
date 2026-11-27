import json
from pathlib import Path
from typing import cast

from ..domain.models import MOODS, ReadingPlan, ReadingPreferences


def load_preferences(path: Path) -> ReadingPreferences | None:
    if not path.exists():
        return None

    payload: object = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("saved preferences must be an object")
    record = cast(dict[str, object], payload)
    mood = record.get("mood")
    favourite_topic = record.get("favourite_topic")
    minutes_per_day = record.get("minutes_per_day")

    if not isinstance(mood, str) or mood not in MOODS:
        raise ValueError("saved mood is not recognised")
    if not isinstance(favourite_topic, str) or not favourite_topic:
        raise ValueError("saved favourite topic must be a string")
    if (
        isinstance(minutes_per_day, bool)
        or not isinstance(minutes_per_day, int)
        or minutes_per_day <= 0
    ):
        raise ValueError("saved minutes per day must be a positive integer")

    return ReadingPreferences(
        mood=mood,
        favourite_topic=favourite_topic,
        minutes_per_day=minutes_per_day,
    )


def save_preferences(path: Path, preferences: ReadingPreferences) -> None:
    payload = {
        "mood": preferences.mood,
        "favourite_topic": preferences.favourite_topic,
        "minutes_per_day": preferences.minutes_per_day,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def save_plan(path: Path, plan: ReadingPlan) -> None:
    payload = {
        "minutes_per_day": plan.preferences.minutes_per_day,
        "total_days": plan.total_days,
        "books": [
            {
                "id": item.book_id,
                "title": item.title,
                "author": item.author,
                "score": item.score,
                "estimated_days": item.estimated_days,
            }
            for item in plan.items
        ],
    }
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
