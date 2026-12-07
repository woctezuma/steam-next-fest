import asyncio
import json
import os

from src.asf_utils import add_and_play
from src.logger import setup_logger

logger = setup_logger(__name__)

PROGRESS_FILE = "played_demos.json"


def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return set(json.load(f))
    return set()


def save_progress(played_appids):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(list(played_appids), f)


def play_demos(appids):
    played = load_progress()
    remaining = [aid for aid in appids if aid not in played]

    if not remaining:
        logger.info("All demos have already been played.")
        return

    logger.info("Playing %d demos (skipped %d already played)", len(remaining), len(played))
    asyncio.run(add_and_play(remaining))

    played.update(remaining)
    save_progress(played)
    logger.info("Progress saved. Total played: %d/%d", len(played), len(appids))
