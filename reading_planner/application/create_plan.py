from pathlib import Path

from ..adapters.catalogue import load_catalogue
from ..adapters.console import ask_preferences
from ..adapters.storage import load_preferences, save_plan, save_preferences
from ..domain.models import DEFAULT_PREFERENCES, ReadingPlan
from ..domain.planning import build_reading_plan
from ..support.telemetry import record_event


def create_reading_plan(
    catalogue_path: Path,
    preferences_path: Path,
    plan_path: Path,
) -> ReadingPlan:
    books = load_catalogue(catalogue_path)
    preferences = load_preferences(preferences_path)

    if preferences is None:
        preferences = ask_preferences(DEFAULT_PREFERENCES)
        save_preferences(preferences_path, preferences)

    plan = build_reading_plan(books, preferences)
    save_plan(plan_path, plan)
    record_event("plan_created", len(plan.items))
    return plan
