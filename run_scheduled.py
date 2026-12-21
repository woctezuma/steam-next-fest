from src.config import get_app_ids
from src.scheduler import schedule_demos
from src.logger import setup_logger

logger = setup_logger(__name__)


def main():
    try:
        app_ids = get_app_ids()
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    interval = 30  # minutes
    logger.info("Starting scheduled demo player for app IDs: %s", app_ids)
    schedule_demos(app_ids, interval)


if __name__ == "__main__":
    main()
