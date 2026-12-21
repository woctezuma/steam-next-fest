import json
import os
import tempfile
import unittest
from unittest.mock import AsyncMock, patch

from src.demo_utils import load_progress, play_demos, save_progress


class PlayDemosTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.progress_file = os.path.join(self.temp_dir.name, "played_demos.json")
        self.progress_patch = patch("src.demo_utils.PROGRESS_FILE", self.progress_file)
        self.progress_patch.start()

    def tearDown(self):
        self.progress_patch.stop()
        self.temp_dir.cleanup()

    async def test_saves_progress_after_successful_play(self):
        add_and_play = AsyncMock(return_value=True)

        with patch("src.demo_utils.add_and_play", new=add_and_play):
            result = await play_demos([2, 1])

        self.assertTrue(result)
        add_and_play.assert_awaited_once_with([2, 1])
        self.assertEqual(load_progress(), {1, 2})
        with open(self.progress_file, encoding="utf-8") as f:
            self.assertEqual(json.load(f), [1, 2])

    async def test_failed_play_does_not_save_progress(self):
        save_progress({1})
        add_and_play = AsyncMock(return_value=False)

        with patch("src.demo_utils.add_and_play", new=add_and_play):
            result = await play_demos([1, 2])

        self.assertFalse(result)
        add_and_play.assert_awaited_once_with([2])
        self.assertEqual(load_progress(), {1})

    async def test_already_played_demos_are_skipped(self):
        save_progress({1, 2})
        add_and_play = AsyncMock(return_value=True)

        with patch("src.demo_utils.add_and_play", new=add_and_play):
            result = await play_demos([1, 2])

        self.assertTrue(result)
        add_and_play.assert_not_awaited()


if __name__ == "__main__":
    unittest.main()
