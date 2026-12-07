import asyncio

from src.config import get_app_ids
from src.demo_utils import play_demos
from src.logger import setup_logger

logger = setup_logger(__name__)


def main():
    app_ids = get_app_ids()
    logger.info("Playing demos for app IDs: %s", app_ids)
    play_demos(app_ids)


if __name__ == "__main__":
    main()
