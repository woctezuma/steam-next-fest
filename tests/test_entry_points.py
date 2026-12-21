import unittest
from unittest.mock import AsyncMock, patch

import run_ASF_IPC
import run_scheduled


class EntryPointTests(unittest.TestCase):
    def test_asf_entry_point_exits_nonzero_after_failed_play(self):
        play_demos = AsyncMock(return_value=False)

        with (
            patch("run_ASF_IPC.get_app_ids", return_value=[1]),
            patch("run_ASF_IPC.play_demos", new=play_demos),
        ):
            with self.assertRaises(SystemExit) as raised:
                run_ASF_IPC.main()

        self.assertEqual(raised.exception.code, 1)
        play_demos.assert_awaited_once_with([1])

    def test_entry_points_report_invalid_configuration(self):
        for module in (run_ASF_IPC, run_scheduled):
            with self.subTest(module=module.__name__):
                with patch.object(
                    module,
                    "get_app_ids",
                    side_effect=ValueError("invalid configuration"),
                ):
                    with self.assertRaises(SystemExit) as raised:
                        module.main()
                self.assertEqual(str(raised.exception), "invalid configuration")

    def test_scheduler_entry_point_uses_the_default_interval(self):
        with (
            patch("run_scheduled.get_app_ids", return_value=[1, 2]),
            patch("run_scheduled.schedule_demos") as schedule_demos,
        ):
            run_scheduled.main()

        schedule_demos.assert_called_once_with([1, 2], 30)


if __name__ == "__main__":
    unittest.main()
