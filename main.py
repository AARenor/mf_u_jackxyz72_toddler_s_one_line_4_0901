"""Write one bedtime negotiation line into the output folder."""

import os
import sys
from pathlib import Path

TEXT = "The last page says ‘The End,’ but the bear is still in the picture, so the story isn’t done yet."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
