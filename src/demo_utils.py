import json
import os

from src.asf_utils import add_and_play
from src.logger import setup_logger

logger = setup_logger(__name__)

PROGRESS_FILE = "played_demos.json"


def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            return set(json.load(f))
    return set()


def save_progress(played_appids):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(sorted(played_appids), f)


async def play_demos(appids):
    played = load_progress()
    remaining = [aid for aid in appids if aid not in played]

    if not remaining:
        logger.info("All demos have already been played.")
        return True

    skipped = len(appids) - len(remaining)
    logger.info("Playing %d demos (skipped %d already played)", len(remaining), skipped)
    success = await add_and_play(remaining)
    if not success:
        logger.error("No progress saved because the demos could not be played")
        return False

    played.update(remaining)
    save_progress(played)
    logger.info("Progress saved. Total played: %d/%d", len(played), len(appids))
    return True
