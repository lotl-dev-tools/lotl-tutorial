import unittest

from reading_planner.domain.models import Book, Mood, ReadingPreferences
from reading_planner.domain.planning import (
    build_reading_plan,
    estimate_reading_days,
    rank_books,
)


def book(
    identifier: str,
    *,
    pages: int = 240,
    mood: Mood = "curious",
    topics: tuple[str, ...] = ("science",),
    available: bool = True,
) -> Book:
    return Book(
        identifier=identifier,
        title=identifier.replace("-", " ").title(),
        author="Test Author",
        pages=pages,
        mood=mood,
        topics=topics,
        available=available,
    )


class PlanningTests(unittest.TestCase):
    preferences = ReadingPreferences(
        mood="curious", favourite_topic="science", minutes_per_day=30
    )

    def test_rank_books_scores_matches_and_excludes_unavailable_books(self) -> None:
        books = [
            book("best"),
            book("topic-only", mood="focused", pages=300),
            book("unavailable", available=False),
        ]

        ranked = rank_books(books, self.preferences)

        self.assertEqual(
            [(candidate.identifier, score) for candidate, score in ranked],
            [("best", 6), ("topic-only", 2)],
        )

    def test_build_reading_plan_caps_the_result_and_totals_days(self) -> None:
        books = [book(f"book-{number}", pages=200 + number) for number in range(4)]

        plan = build_reading_plan(books, self.preferences)

        self.assertEqual(len(plan.items), 3)
        self.assertEqual(
            plan.total_days, sum(item.estimated_days for item in plan.items)
        )

    def test_estimate_reading_days_rejects_non_positive_time(self) -> None:
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            estimate_reading_days(200, 0)


if __name__ == "__main__":
    unittest.main()
