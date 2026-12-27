"""Check that provider outages and error cards preserve the last valid image."""

import io
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Event, Thread
from unittest.mock import patch
from urllib.error import URLError

from refresh_spotify import refresh_spotify

OLD_CARD = (
    b'<svg xmlns="http://www.w3.org/2000/svg" '
    b'aria-label="Last played on Spotify: example"><text>old</text></svg>'
)
NEW_CARD = OLD_CARD.replace(b"old", b"new")


class SpotifyRefreshTest(unittest.TestCase):
    def test_corrupt_snapshot_does_not_block_refresh(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            previous = Path(directory) / "previous"
            previous.mkdir()
            backup = previous / "spotify.svg"
            backup.write_bytes(b"<svg")
            output = Path(directory) / "output"
            destination = output / "spotify.svg"
            with patch("refresh_spotify.fetch_card", return_value=NEW_CARD):
                refresh_spotify(previous, output)
            self.assertEqual(destination.read_bytes(), NEW_CARD)
            with patch("refresh_spotify.fetch_card", side_effect=URLError("offline")):
                with self.assertRaisesRegex(RuntimeError, "No valid Spotify snapshot"):
                    refresh_spotify(previous, Path(directory) / "empty")
                for name, invalid in (
                    ("missing", None),
                    ("truncated", b"<svg"),
                    ("oversized", OLD_CARD.ljust(2_000_001)),
                ):
                    if invalid is None:
                        backup.unlink()
                    else:
                        backup.write_bytes(invalid)
                    with (
                        self.subTest(backup=name),
                        patch.object(Path, "write_bytes", side_effect=PermissionError),
                    ):
                        refresh_spotify(previous, output)
                        self.assertEqual(destination.read_bytes(), NEW_CARD)

    def test_refresh_and_outage_fallback(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            previous = Path(directory) / "previous"
            previous.mkdir()
            (previous / "spotify.svg").write_bytes(OLD_CARD)
            output = Path(directory) / "output"
            fresh = NEW_CARD.replace(
                b"<text>new</text>", b"<g><a><text><tspan>new</tspan></text></a></g>"
            ).ljust(2_000_000)
            with patch("refresh_spotify.fetch_card", return_value=fresh):
                refresh_spotify(previous, output)
            self.assertEqual((output / "spotify.svg").read_bytes(), fresh)
            for name, failure in (
                ("offline", URLError("offline")),
                ("html", b"<html>Unavailable</html>"),
                ("truncated", b"<svg"),
                ("encoding", b'<?xml version="1.0" encoding="unknown"?>' + NEW_CARD),
                (
                    "error",
                    b'<svg xmlns="http://www.w3.org/2000/svg"><text>Error</text></svg>',
                ),
                ("empty", NEW_CARD.replace(b"<text>new</text>", b"")),
                ("metadata only", NEW_CARD.replace(b"<text>new</text>", b"<title>new</title>")),
                ("empty group", NEW_CARD.replace(b"<text>new</text>", b"<g><text/></g>")),
                ("definition", NEW_CARD.replace(b"<text>new</text>", b"<defs><text>new</text></defs>")),
                ("child title", NEW_CARD.replace(b">new<", b"><title>new</title><")),
                ("orphan span", NEW_CARD.replace(b"<text>new</text>", b"<g><tspan>new</tspan></g>")),
                ("hidden", NEW_CARD.replace(b"<text>", b'<text display="none">')),
                ("no tracks", NEW_CARD.replace(b"example", b" ")),
                ("oversized", fresh + b" "),
            ):
                with (
                    self.subTest(failure=name),
                    patch("refresh_spotify.fetch_card", side_effect=[failure]),
                    redirect_stdout(io.StringIO()),
                ):
                    (output / "spotify.svg").write_bytes(NEW_CARD)
                    refresh_spotify(previous, output)
                    self.assertEqual((output / "spotify.svg").read_bytes(), OLD_CARD)
            with (
                patch("refresh_spotify.fetch_card", side_effect=URLError("offline")),
                self.assertRaisesRegex(RuntimeError, "No valid Spotify snapshot"),
            ):
                refresh_spotify(Path(directory) / "missing", Path(directory) / "empty")

    def test_interrupted_write_preserves_existing_card(self) -> None:
        def partial_write(path: Path, content: bytes) -> int:
            with path.open("wb") as stream:
                stream.write(content[:4])
            raise OSError("disk full")

        with tempfile.TemporaryDirectory() as directory:
            previous = Path(directory) / "previous"
            previous.mkdir()
            (previous / "spotify.svg").write_bytes(NEW_CARD)
            output = Path(directory) / "output"
            output.mkdir()
            destination = output / "spotify.svg"
            for response in (NEW_CARD, URLError("offline")):
                destination.write_bytes(OLD_CARD)
                with (
                    self.subTest(response=type(response).__name__),
                    patch("refresh_spotify.fetch_card", side_effect=[response]),
                    patch.object(Path, "write_bytes", partial_write),
                ):
                    with self.assertRaisesRegex(OSError, "disk full"):
                        refresh_spotify(previous, output)
                    self.assertEqual(destination.read_bytes(), OLD_CARD)
                    self.assertEqual(list(output.iterdir()), [destination])

    def test_real_http_refresh_and_slow_response_fallback(self) -> None:
        stopped = Event()
        requested = Event()
        disconnected = Event()

        real_popen = subprocess.Popen

        def start_fetch(*args, **kwargs):
            # Start the short test deadline after the real request reaches the server.
            child = real_popen(*args, **kwargs)
            requested.wait(30)
            return child

        class Provider(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                requested.set()
                if self.path != "/slow-headers":
                    self.send_response(200)
                    self.end_headers()
                if self.path == "/fresh":
                    self.wfile.write(NEW_CARD)
                    return
                try:
                    for _ in range(300):
                        if stopped.wait(0.05):
                            break
                        self.wfile.write(b"x")
                        self.wfile.flush()
                except OSError:
                    disconnected.set()

        with ThreadingHTTPServer(("127.0.0.1", 0), Provider) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with tempfile.TemporaryDirectory() as directory:
                    previous = Path(directory) / "previous"
                    previous.mkdir()
                    (previous / "spotify.svg").write_bytes(OLD_CARD)
                    output = Path(directory) / "output"
                    for route in ("fresh", "slow-body", "slow-headers"):
                        requested.clear()
                        disconnected.clear()
                        deadline = 15 if route == "fresh" else 1
                        with (
                            self.subTest(route=route),
                            patch("subprocess.Popen", side_effect=start_fetch),
                            patch("subprocess.run", wraps=subprocess.run) as fetch,
                            patch("refresh_spotify.FETCH_TIMEOUT_SECONDS", deadline),
                            patch(
                                "refresh_spotify.SPOTIFY_URL",
                                f"http://127.0.0.1:{server.server_port}/{route}",
                            ),
                            redirect_stdout(io.StringIO()) as messages,
                        ):
                            refresh_spotify(previous, output)
                            self.assertEqual(fetch.call_args.kwargs["timeout"], deadline)
                            self.assertTrue(requested.is_set())
                            self.assertEqual(
                                (output / "spotify.svg").read_bytes(),
                                NEW_CARD if route == "fresh" else OLD_CARD,
                            )
                            if route != "fresh":
                                self.assertIn("TimeoutExpired", messages.getvalue())
                                self.assertTrue(disconnected.wait(2))
            finally:
                stopped.set()
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    unittest.main()
