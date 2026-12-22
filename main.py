#!/usr/bin/env python3
"""The cat clearly did not knock over that mug.

Evidence note: one raised wet paw, three coffee pawprints, and a
completely innocent face. This program copies the bundled square
picture to the required output location, unchanged on every run.
"""

import os
import pathlib
import shutil


HERE = pathlib.Path(__file__).resolve().parent
PICTURE = HERE / "entry.jpg"


def choose_output_dir():
    preferred = pathlib.Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-probe"
        probe.write_bytes(b"ok")
        probe.unlink()
        return preferred
    except OSError:
        fallback = pathlib.Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def clear_contents(folder):
    for child in folder.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main():
    if not PICTURE.is_file():
        raise SystemExit(f"missing bundled picture: {PICTURE}")
    folder = choose_output_dir()
    clear_contents(folder)
    destination = folder / "entry.png"
    destination.write_bytes(PICTURE.read_bytes())
    print(f"wrote {destination} ({destination.stat().st_size} bytes); the cat was never anywhere near it")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
