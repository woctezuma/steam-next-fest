import asyncio
import websockets

from src.logger import setup_logger

logger = setup_logger(__name__)


async def handler(websocket):
    while True:
        message = await websocket.recv()
        logger.info("Steam event: %s", message)


async def main():
    url = "ws://localhost:8181"
    logger.info("Connecting to SteamWebPipes at %s", url)
    async with websockets.connect(url) as ws:
        await handler(ws)
        await asyncio.Future()  # run forever


if __name__ == "__main__":
    asyncio.run(main())
