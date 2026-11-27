"""Write a small, deterministic thank-you using only the standard library."""

import os
from pathlib import Path


TEXT = """Thank you for staying with these few words.

I think of a lamp left on at a plain table.
Not bright enough to fill the room.
Just enough for someone to sit down
without having to explain the day.

The light stops at the edge of the table.
Its kindness does not.
No one has to look less tired.
Nothing has to be made worth the light.

You have given this small thing your attention.
That is not nothing.
For a little while, it has had somewhere to be.

This is what I wanted to give back:
a place in the light that was never waiting
for you to earn it."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
