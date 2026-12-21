import unittest

from src.steam_api import REQUEST_TIMEOUT_SECONDS, fetch_demo_appids


class FakeResponse:
    def __init__(self, status, payload=None):
        self.status = status
        self.payload = payload

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        return None

    async def json(self):
        return self.payload


class FakeSession:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def get(self, url, timeout):
        self.calls.append((url, timeout))
        return self.response


class SteamApiTests(unittest.IsolatedAsyncioTestCase):
    async def test_fetches_app_ids_with_a_timeout(self):
        response = FakeResponse(200, {"items": [{"appid": 1}, {"appid": 2}]})
        session = FakeSession(response)

        appids = await fetch_demo_appids(session, sale_id=999)

        self.assertEqual(appids, [1, 2])
        self.assertEqual(len(session.calls), 1)
        url, timeout = session.calls[0]
        self.assertEqual(
            url,
            "https://steamdb.info/api/GetGraph/?type=sales&category=999",
        )
        self.assertEqual(timeout.total, REQUEST_TIMEOUT_SECONDS)

    async def test_returns_an_empty_list_for_http_errors(self):
        session = FakeSession(FakeResponse(503))

        appids = await fetch_demo_appids(session, sale_id=999)

        self.assertEqual(appids, [])


if __name__ == "__main__":
    unittest.main()
