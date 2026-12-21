import asyncio

from src.config import get_app_ids
from src.demo_utils import play_demos
from src.logger import setup_logger

logger = setup_logger(__name__)


def main():
    try:
        app_ids = get_app_ids()
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    logger.info("Playing demos for app IDs: %s", app_ids)
    success = asyncio.run(play_demos(app_ids))
    if not success:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
