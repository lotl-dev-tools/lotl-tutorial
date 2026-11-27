from pathlib import Path

from ..domain.models import MOODS, ReadingPlan, ReadingPreferences


def ask_preferences(default: ReadingPreferences) -> ReadingPreferences:
    mood_text = input(f"Mood {MOODS} [{default.mood}]: ").strip()
    mood = mood_text or default.mood
    if mood not in MOODS:
        raise ValueError(f"mood must be one of {', '.join(MOODS)}")

    topic_text = input(f"Favourite topic [{default.favourite_topic}]: ").strip()
    favourite_topic = topic_text or default.favourite_topic

    minutes_text = input(f"Minutes per day [{default.minutes_per_day}]: ").strip()
    minutes_per_day = int(minutes_text) if minutes_text else default.minutes_per_day
    if minutes_per_day <= 0:
        raise ValueError("minutes per day must be greater than zero")

    return ReadingPreferences(
        mood=mood,
        favourite_topic=favourite_topic,
        minutes_per_day=minutes_per_day,
    )


def show_plan(plan: ReadingPlan, output_path: Path) -> None:
    print("\nYour reading plan")
    if not plan.items:
        print("No available books matched the catalogue.")
        return

    for position, item in enumerate(plan.items, start=1):
        print(
            f"{position}. {item.title} by {item.author} "
            f"({item.estimated_days} days, score {item.score})"
        )
    print(f"\nSaved {plan.total_days} reading days to {output_path}")


def show_error(message: str) -> None:
    print(f"Could not create a reading plan: {message}")
