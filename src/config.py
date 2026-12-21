import os


def get_app_ids():
    env_ids = os.getenv("STEAM_DEMO_APP_IDS")
    if not env_ids or not env_ids.strip():
        raise ValueError(
            "STEAM_DEMO_APP_IDS must be set to a comma-separated list of Steam app IDs"
        )

    try:
        app_ids = [int(aid.strip()) for aid in env_ids.split(",") if aid.strip()]
    except ValueError as exc:
        raise ValueError("STEAM_DEMO_APP_IDS must contain only integer app IDs") from exc

    if not app_ids or any(aid <= 0 for aid in app_ids):
        raise ValueError("STEAM_DEMO_APP_IDS must contain positive integer app IDs")

    return app_ids
