from math import ceil

from .models import Book, PlanItem, ReadingPlan, ReadingPreferences

MAX_PLAN_BOOKS = 3
MOOD_MATCH_POINTS = 3
TOPIC_MATCH_POINTS = 2
SHORT_BOOK_POINTS = 1
SHORT_BOOK_PAGES = 240
PAGES_PER_HOUR = 40


def score_book(book: Book, preferences: ReadingPreferences) -> int:
    score = 0
    if book.mood == preferences.mood:
        score += MOOD_MATCH_POINTS
    if preferences.favourite_topic in book.topics:
        score += TOPIC_MATCH_POINTS
    if book.pages <= SHORT_BOOK_PAGES:
        score += SHORT_BOOK_POINTS
    return score


def ranked_book_key(ranked_book: tuple[Book, int]) -> tuple[int, str]:
    book, score = ranked_book
    return (-score, book.title)


def rank_books(
    books: list[Book], preferences: ReadingPreferences
) -> list[tuple[Book, int]]:
    ranked = [(book, score_book(book, preferences)) for book in books if book.available]
    return sorted(ranked, key=ranked_book_key)


def estimate_reading_days(pages: int, minutes_per_day: int) -> int:
    if minutes_per_day <= 0:
        raise ValueError("minutes per day must be greater than zero")
    pages_per_day = PAGES_PER_HOUR * minutes_per_day / 60
    return max(1, ceil(pages / pages_per_day))


def build_reading_plan(
    books: list[Book], preferences: ReadingPreferences
) -> ReadingPlan:
    ranked_books = rank_books(books, preferences)[:MAX_PLAN_BOOKS]
    items = tuple(
        PlanItem(
            book_id=book.identifier,
            title=book.title,
            author=book.author,
            score=score,
            estimated_days=estimate_reading_days(
                book.pages, preferences.minutes_per_day
            ),
        )
        for book, score in ranked_books
    )
    return ReadingPlan(
        preferences=preferences,
        items=items,
        total_days=sum(item.estimated_days for item in items),
    )
