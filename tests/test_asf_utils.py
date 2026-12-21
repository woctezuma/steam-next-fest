import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

from src.asf_utils import (
    RETRY_DELAY,
    add_and_play,
    get_addlicense_command,
    get_play_command,
    get_resume_command,
    send_command,
)


def make_asf(post):
    return SimpleNamespace(Api=SimpleNamespace(Command=SimpleNamespace(post=post)))


def make_ipc_context(asf):
    context = MagicMock()
    context.__aenter__ = AsyncMock(return_value=asf)
    context.__aexit__ = AsyncMock(return_value=None)
    return context


class CommandTests(unittest.TestCase):
    def test_builds_asf_commands(self):
        self.assertEqual(get_addlicense_command([1, 2]), "addlicense a/1,a/2")
        self.assertEqual(get_play_command([1, 2]), "play 1,2")
        self.assertEqual(get_resume_command(), "resume")


class SendCommandTests(unittest.IsolatedAsyncioTestCase):
    async def test_retries_a_failed_response(self):
        failure = SimpleNamespace(success=False, message="failed", result=None)
        success = SimpleNamespace(success=True, message="", result="ok")
        post = AsyncMock(side_effect=[failure, success])
        asf = make_asf(post)

        with patch("src.asf_utils.asyncio.sleep", new=AsyncMock()) as sleep:
            response = await send_command(asf, "play 1", verbose=False, retries=2)

        self.assertIs(response, success)
        self.assertEqual(post.await_count, 2)
        sleep.assert_awaited_once_with(RETRY_DELAY)

    async def test_returns_none_after_exhausted_exceptions(self):
        post = AsyncMock(side_effect=OSError("offline"))
        asf = make_asf(post)

        with patch("src.asf_utils.asyncio.sleep", new=AsyncMock()) as sleep:
            response = await send_command(asf, "play 1", verbose=False, retries=2)

        self.assertIsNone(response)
        self.assertEqual(post.await_count, 2)
        sleep.assert_awaited_once_with(RETRY_DELAY)


class AddAndPlayTests(unittest.IsolatedAsyncioTestCase):
    async def test_returns_true_after_successful_play(self):
        asf = object()
        response = SimpleNamespace(success=True)
        addlicense = AsyncMock(return_value=response)
        play = AsyncMock(return_value=response)
        resume = AsyncMock(return_value=response)

        with (
            patch("src.asf_utils.IPC", return_value=make_ipc_context(asf)),
            patch("src.asf_utils.addlicense", new=addlicense),
            patch("src.asf_utils.play", new=play),
            patch("src.asf_utils.resume", new=resume),
        ):
            result = await add_and_play([1, 2])

        self.assertTrue(result)
        addlicense.assert_awaited_once_with(asf, [1, 2])
        play.assert_awaited_once_with(asf, [1, 2])
        resume.assert_awaited_once_with(asf)

    async def test_stops_when_addlicense_fails(self):
        addlicense = AsyncMock(return_value=None)
        play = AsyncMock()
        resume = AsyncMock()

        with (
            patch("src.asf_utils.IPC", return_value=make_ipc_context(object())),
            patch("src.asf_utils.addlicense", new=addlicense),
            patch("src.asf_utils.play", new=play),
            patch("src.asf_utils.resume", new=resume),
        ):
            result = await add_and_play([1])

        self.assertFalse(result)
        play.assert_not_awaited()
        resume.assert_not_awaited()

    async def test_stops_when_play_fails(self):
        response = SimpleNamespace(success=True)
        addlicense = AsyncMock(return_value=response)
        play = AsyncMock(return_value=None)
        resume = AsyncMock()

        with (
            patch("src.asf_utils.IPC", return_value=make_ipc_context(object())),
            patch("src.asf_utils.addlicense", new=addlicense),
            patch("src.asf_utils.play", new=play),
            patch("src.asf_utils.resume", new=resume),
        ):
            result = await add_and_play([1])

        self.assertFalse(result)
        resume.assert_not_awaited()

    async def test_play_success_is_preserved_when_resume_fails(self):
        response = SimpleNamespace(success=True)
        addlicense = AsyncMock(return_value=response)
        play = AsyncMock(return_value=response)
        resume = AsyncMock(return_value=None)

        with (
            patch("src.asf_utils.IPC", return_value=make_ipc_context(object())),
            patch("src.asf_utils.addlicense", new=addlicense),
            patch("src.asf_utils.play", new=play),
            patch("src.asf_utils.resume", new=resume),
        ):
            result = await add_and_play([1])

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
