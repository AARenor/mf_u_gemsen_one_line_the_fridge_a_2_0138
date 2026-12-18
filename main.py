"""Write one short line for make.fun's midnight-fridge bounty."""

import os
import sys
from pathlib import Path

TEXT = "I eat standing up with the door still open, one hand on the handle, so if anyone walks in it looks like I'm still deciding."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
