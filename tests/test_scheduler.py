import unittest
from unittest.mock import AsyncMock, patch

from src.scheduler import run_scheduled


class SchedulerTests(unittest.IsolatedAsyncioTestCase):
    async def test_awaits_play_and_sleeps_for_the_configured_interval(self):
        play_demos = AsyncMock(return_value=True)
        sleep = AsyncMock(side_effect=RuntimeError("stop"))

        with (
            patch("src.scheduler.play_demos", new=play_demos),
            patch("src.scheduler.asyncio.sleep", new=sleep),
        ):
            with self.assertRaisesRegex(RuntimeError, "stop"):
                await run_scheduled([1], interval_minutes=15)

        play_demos.assert_awaited_once_with([1])
        sleep.assert_awaited_once_with(900)

    async def test_failed_session_does_not_stop_future_sessions(self):
        play_demos = AsyncMock(return_value=False)
        sleep = AsyncMock(side_effect=[None, RuntimeError("stop")])

        with (
            patch("src.scheduler.play_demos", new=play_demos),
            patch("src.scheduler.asyncio.sleep", new=sleep),
        ):
            with self.assertRaisesRegex(RuntimeError, "stop"):
                await run_scheduled([1])

        self.assertEqual(play_demos.await_count, 2)
        self.assertEqual(sleep.await_count, 2)

    async def test_session_exception_does_not_stop_future_sessions(self):
        play_demos = AsyncMock(side_effect=[OSError("offline"), True])
        sleep = AsyncMock(side_effect=[None, RuntimeError("stop")])

        with (
            patch("src.scheduler.play_demos", new=play_demos),
            patch("src.scheduler.asyncio.sleep", new=sleep),
        ):
            with self.assertRaisesRegex(RuntimeError, "stop"):
                await run_scheduled([1])

        self.assertEqual(play_demos.await_count, 2)
        self.assertEqual(sleep.await_count, 2)


if __name__ == "__main__":
    unittest.main()
