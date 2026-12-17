"""Write the one-line works-on-my-machine excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I asked the laptop what the README should say. It said 'works on my machine.' I don't argue with hardware."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
