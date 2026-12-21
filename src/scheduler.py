import asyncio

from src.demo_utils import play_demos
from src.logger import setup_logger

logger = setup_logger(__name__)


async def run_scheduled(appids, interval_minutes=30):
    while True:
        logger.info("Starting scheduled demo play session...")
        try:
            success = await play_demos(appids)
        except Exception:
            logger.exception("Demo play session raised an exception")
        else:
            if not success:
                logger.error("Demo play session failed; progress was not updated")
        logger.info("Next session in %d minutes", interval_minutes)
        await asyncio.sleep(interval_minutes * 60)


def schedule_demos(appids, interval_minutes=30):
    logger.info("Scheduling demos every %d minutes", interval_minutes)
    asyncio.run(run_scheduled(appids, interval_minutes))
