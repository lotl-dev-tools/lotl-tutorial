import json
from pathlib import Path
from typing import cast

from ..domain.models import MOODS, Book


def _book_from_json(value: object) -> Book:
    if not isinstance(value, dict):
        raise ValueError("each catalogue entry must be an object")
    record = cast(dict[str, object], value)

    identifier = record.get("id")
    title = record.get("title")
    author = record.get("author")
    pages = record.get("pages")
    mood = record.get("mood")
    topics = record.get("topics")
    available = record.get("available")

    if not all(isinstance(item, str) for item in (identifier, title, author)):
        raise ValueError("book id, title, and author must be strings")
    if isinstance(pages, bool) or not isinstance(pages, int) or pages <= 0:
        raise ValueError("book pages must be a positive integer")
    if not isinstance(mood, str) or mood not in MOODS:
        raise ValueError("book mood is not recognised")
    if not isinstance(topics, list):
        raise ValueError("book topics must be a list of strings")
    topic_values = cast(list[object], topics)
    if not all(isinstance(topic, str) for topic in topic_values):
        raise ValueError("book topics must be a list of strings")
    if not isinstance(available, bool):
        raise ValueError("book availability must be true or false")

    return Book(
        identifier=cast(str, identifier),
        title=cast(str, title),
        author=cast(str, author),
        pages=pages,
        mood=mood,
        topics=tuple(cast(list[str], topic_values)),
        available=available,
    )


def load_catalogue(path: Path) -> list[Book]:
    payload: object = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("catalogue must contain a list of books")
    values = cast(list[object], payload)
    return [_book_from_json(value) for value in values]
