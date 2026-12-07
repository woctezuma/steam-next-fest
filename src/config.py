import os

DEFAULT_APP_IDS = [1884590, 1905170]  # "Tinykin Demo" and "Hell Pie Demo"


def get_app_ids():
    env_ids = os.getenv("STEAM_DEMO_APP_IDS")
    if env_ids:
        return [int(aid.strip()) for aid in env_ids.split(",") if aid.strip()]
    return DEFAULT_APP_IDS
