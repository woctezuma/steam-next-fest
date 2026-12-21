import aiohttp

from src.logger import setup_logger

logger = setup_logger(__name__)

REQUEST_TIMEOUT_SECONDS = 30


async def fetch_demo_appids(session, sale_id):
    url = f"https://steamdb.info/api/GetGraph/?type=sales&category={sale_id}"
    timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT_SECONDS)
    try:
        async with session.get(url, timeout=timeout) as resp:
            if resp.status != 200:
                logger.error("Failed to fetch sale data: HTTP %d", resp.status)
                return []
            data = await resp.json()
            appids = []
            for item in data.get("items", []):
                appid = item.get("appid")
                if appid:
                    appids.append(appid)
            logger.info("Fetched %d demo app IDs from SteamDB", len(appids))
            return appids
    except Exception as e:
        logger.exception("Error fetching demos: %s", str(e))
        return []


async def get_all_demos(sale_id):
    async with aiohttp.ClientSession() as session:
        return await fetch_demo_appids(session, sale_id)
