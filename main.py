"""Emit the gift-tag entry for this contest."""

import os
from pathlib import Path

# Final tag: the sign-off carries the joke, so it stays last.
TAG_TEXT = "To: Kevin — your 3rd spare house key since March. Stop locking yourself out. Merry Christmas, your locksmith"


def drop_entry():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TAG_TEXT, encoding="utf-8")


if __name__ == "__main__":
    drop_entry()
