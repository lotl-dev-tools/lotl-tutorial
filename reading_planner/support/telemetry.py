import logging


def record_event(event: str, item_count: int) -> None:
    logging.info("reading_planner.%s item_count=%d", event, item_count)
