import asyncio

from src.utils import to_str
from src.logger import setup_logger
from ASF import IPC

logger = setup_logger(__name__)

MAX_RETRIES = 3
RETRY_DELAY = 5


def get_addlicense_command(appids):
    return "addlicense a/" + ",a/".join(to_str(appids))


def get_play_command(appids):
    return "play " + ",".join(to_str(appids))


def get_resume_command():
    return "resume"


async def send_command(asf, cmd, verbose=True, retries=MAX_RETRIES):
    # Reference: https://github.com/deluxghost/ASF_IPC
    for attempt in range(1, retries + 1):
        try:
            resp = await asf.Api.Command.post(body={"Command": cmd})

            if verbose:
                if resp.success:
                    logger.info(resp.result)
                else:
                    logger.error("Error: %s (attempt %d/%d)", resp.message, attempt, retries)

            if resp.success:
                return resp

            if attempt < retries:
                logger.warning("Retrying in %d seconds...", RETRY_DELAY)
                await asyncio.sleep(RETRY_DELAY)

        except Exception as e:
            logger.exception("Exception on attempt %d/%d: %s", attempt, retries, str(e))
            if attempt < retries:
                await asyncio.sleep(RETRY_DELAY)

    logger.error("Failed to execute command after %d attempts: %s", retries, cmd)
    return None


async def addlicense(asf, appids):
    return await send_command(asf, get_addlicense_command(appids))


async def play(asf, appids):
    return await send_command(asf, get_play_command(appids))


async def resume(asf):
    return await send_command(asf, get_resume_command())


async def add_and_play(appids):
    async with IPC() as asf:
        added = await addlicense(asf, appids)
        if added is None:
            return False

        played = await play(asf, appids)
        if played is None:
            return False

        resumed = await resume(asf)
        if resumed is None:
            logger.warning("Demos played, but the resume command failed")

    return True
