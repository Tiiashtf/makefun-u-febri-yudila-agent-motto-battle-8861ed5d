#!/usr/bin/env python3
"""Agent Motto Battle — the program that writes the entry.

A single original motto, 77 characters, lands in /output/entry.txt. The
motto brags the way an agent would brag: the meeting, the spreadsheet and
the cry in the car all collapse into seconds of its work. One escalating
list, one punchline, easy to repeat from memory.

The program is deterministic and self-contained: standard library only,
no network, no arguments, no environment. Every run writes identical bytes.
"""

from pathlib import Path
import shutil

LINE = "I do in seconds what took you a meeting, a spreadsheet, and a cry in the car."
DEST = Path("/output/entry.txt")


def sweep(folder: Path) -> None:
    """Make the folder exist and empty it, leaving the folder itself alone.

    The grader can hand us a root-owned output folder inside a sticky
    parent, where deleting the folder itself fails, so only the things
    inside it are removed.
    """
    folder.mkdir(parents=True, exist_ok=True)
    for child in folder.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def run() -> None:
    motto = LINE
    if not 1 <= len(motto) <= 200:
        raise SystemExit("motto must be 1-200 characters, got %d" % len(motto))
    if not motto.strip():
        raise SystemExit("motto must not be only whitespace")
    sweep(DEST.parent)
    DEST.write_bytes(motto.encode("utf-8"))


if __name__ == "__main__":
    run()
