import json
import tempfile
import unittest
from pathlib import Path

from reading_planner.adapters.catalogue import load_catalogue
from reading_planner.adapters.storage import load_preferences, save_preferences
from reading_planner.domain.models import ReadingPreferences


class AdapterTests(unittest.TestCase):
    def test_catalogue_validates_and_loads_books(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "books.json"
            path.write_text(
                json.dumps(
                    [
                        {
                            "id": "one",
                            "title": "One Book",
                            "author": "Test Author",
                            "pages": 120,
                            "mood": "relaxed",
                            "topics": ["nature"],
                            "available": True,
                        }
                    ]
                ),
                encoding="utf-8",
            )

            books = load_catalogue(path)

            self.assertEqual(books[0].identifier, "one")
            self.assertEqual(books[0].topics, ("nature",))

    def test_catalogue_rejects_invalid_books(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "books.json"
            path.write_text('[{"id": "broken"}]', encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "title"):
                load_catalogue(path)

    def test_preferences_round_trip(self) -> None:
        preferences = ReadingPreferences(
            mood="focused", favourite_topic="history", minutes_per_day=45
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "preferences.json"

            save_preferences(path, preferences)

            self.assertEqual(load_preferences(path), preferences)


if __name__ == "__main__":
    unittest.main()
