from pathlib import Path

from .adapters.console import show_error, show_plan
from .application.create_plan import create_reading_plan
from .support.telemetry import record_event

CATALOGUE_PATH = Path(__file__).with_name("books.json")
PREFERENCES_PATH = Path(".reading-planner-preferences.json")
PLAN_PATH = Path("reading-plan.json")


def main() -> int:
    try:
        plan = create_reading_plan(CATALOGUE_PATH, PREFERENCES_PATH, PLAN_PATH)
        show_plan(plan, PLAN_PATH)
    except (EOFError, OSError, ValueError) as error:
        record_event("plan_failed", 0)
        show_error(str(error))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
