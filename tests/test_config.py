import os
import unittest
from unittest.mock import patch

from src.config import get_app_ids


class ConfigTests(unittest.TestCase):
    def test_reads_comma_separated_app_ids(self):
        with patch.dict(os.environ, {"STEAM_DEMO_APP_IDS": " 123, 456 "}, clear=True):
            self.assertEqual(get_app_ids(), [123, 456])

    def test_rejects_missing_or_blank_app_ids(self):
        for value in (None, "", "   "):
            with self.subTest(value=value):
                env = {} if value is None else {"STEAM_DEMO_APP_IDS": value}
                with patch.dict(os.environ, env, clear=True):
                    with self.assertRaisesRegex(ValueError, "must be set"):
                        get_app_ids()

    def test_rejects_non_integer_app_ids(self):
        with patch.dict(os.environ, {"STEAM_DEMO_APP_IDS": "123,abc"}, clear=True):
            with self.assertRaisesRegex(ValueError, "only integer"):
                get_app_ids()

    def test_rejects_empty_and_non_positive_app_ids(self):
        for value in (",,", "0", "-1"):
            with self.subTest(value=value):
                with patch.dict(os.environ, {"STEAM_DEMO_APP_IDS": value}, clear=True):
                    with self.assertRaisesRegex(ValueError, "positive integer"):
                        get_app_ids()


if __name__ == "__main__":
    unittest.main()
