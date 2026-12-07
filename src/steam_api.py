import aiohttp

from src.logger import setup_logger

logger = setup_logger(__name__)

STEAM_API_URL = "https://store.steampowered.com/api/appdetails"
NEXT_FEST_SALE_ID = 3337742851854054341


async def fetch_demo_appids(session, sale_id=NEXT_FEST_SALE_ID):
    url = f"https://steamdb.info/api/GetGraph/?type=sales&category={sale_id}"
    try:
        async with session.get(url) as resp:
            if resp.status != 200:
                logger.error("Failed to fetch sale data: HTTP %d", resp.status)
                return []
            data = await resp.json()
            appids = []
            for item in data.get("items", []):
                appid = item.get("appid")
                if appid:
                    appids.append(appid)
            logger.info("Fetched %d demo app IDs from Steam", len(appids))
            return appids
    except Exception as e:
        logger.exception("Error fetching demos: %s", str(e))
        return []


async def get_all_demos():
    async with aiohttp.ClientSession() as session:
        return await fetch_demo_appids(session)
