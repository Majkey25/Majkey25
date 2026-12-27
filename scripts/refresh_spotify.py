"""Refresh the Spotify card while retaining a valid snapshot during outages."""

import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

SPOTIFY_URL = (
    "https://spotify-recently-played.jeffreyca.workers.dev/svg"
    "?user=an3l6poe03o6g6htrdrs0hgjy&count=4&unique=1&width=300"
    "&time=0&now_playing=0&profile=off"
)
FETCH_TIMEOUT_SECONDS = 30
MAX_CARD_BYTES = 2_000_000


def fetch_card() -> bytes:
    # A socket timeout alone allows an endless trickle of response bytes.
    return subprocess.run(
        [sys.executable, __file__, "--fetch", SPOTIFY_URL],
        capture_output=True,
        check=True,
        timeout=FETCH_TIMEOUT_SECONDS,
    ).stdout


def validate_card(content: bytes) -> None:
    if len(content) > MAX_CARD_BYTES:
        raise ValueError("Response exceeds 2 MB")
    try:
        root = ElementTree.fromstring(content)
    except LookupError as error:
        raise ValueError("Unknown SVG encoding") from error
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Response is not an SVG")
    label, _, tracks = root.get("aria-label", "").partition(":")
    has_text = any(
        "".join(node.itertext()).strip()
        for node in root.iter("{http://www.w3.org/2000/svg}text")
    )
    if label != "Last played on Spotify" or not tracks.strip() or not has_text:
        raise ValueError("Response does not contain a Spotify history card")


def write_card(destination: Path, content: bytes) -> None:
    with tempfile.TemporaryDirectory(dir=destination.parent) as directory:
        staged = Path(directory) / destination.name
        staged.write_bytes(content)
        staged.replace(destination)


def restore_card(backup: Path, destination: Path) -> None:
    for snapshot in (backup, destination):
        try:
            with snapshot.open("rb") as stream:
                content = stream.read(MAX_CARD_BYTES + 1)
            validate_card(content)
        except (OSError, ValueError, ElementTree.ParseError) as error:
            if snapshot == destination:
                raise RuntimeError("No valid Spotify snapshot") from error
            continue
        if snapshot != destination:
            write_card(destination, content)
        return


def refresh_spotify(previous: Path, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    destination = output / "spotify.svg"
    backup = previous / "spotify.svg"
    try:
        content = fetch_card()
        validate_card(content)
    except (
        OSError,
        subprocess.SubprocessError,
        ValueError,
        ElementTree.ParseError,
    ) as error:
        restore_card(backup, destination)
        print(f"::warning::Spotify: {type(error).__name__}; keeping previous snapshot")
        return
    write_card(destination, content)
    print("Updated spotify.svg")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--fetch":
        request = Request(
            sys.argv[2], headers={"User-Agent": "Majkey25-profile-widgets"}
        )
        with urlopen(request, timeout=FETCH_TIMEOUT_SECONDS) as response:
            sys.stdout.buffer.write(response.read(MAX_CARD_BYTES + 1))
    else:
        refresh_spotify(Path(sys.argv[1]), Path(sys.argv[2]))
