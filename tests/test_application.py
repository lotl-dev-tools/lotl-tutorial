import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from reading_planner.__main__ import CATALOGUE_PATH
from reading_planner.application.create_plan import create_reading_plan


class ApplicationTests(unittest.TestCase):
    def test_create_plan_collects_and_persists_missing_preferences(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            preferences_path = root / "preferences.json"
            plan_path = root / "plan.json"

            with patch("builtins.input", side_effect=["relaxed", "nature", "45"]):
                plan = create_reading_plan(CATALOGUE_PATH, preferences_path, plan_path)

            self.assertEqual(plan.items[0].book_id, "maps-of-quiet-places")
            self.assertTrue(preferences_path.exists())
            self.assertTrue(plan_path.exists())


if __name__ == "__main__":
    unittest.main()
