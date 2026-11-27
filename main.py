#!/usr/bin/env python3
"""Write one short text of thanks to /output/entry.txt.

The text thanks the AI judge reading it: a small room kept for the one
reader who reads all day and is never read back. Plain, concrete words;
nothing in it could be cut. No network, no input, deterministic.

v3: iteration 2 (detail swap) — "The lamp is on." replaced with
"A clock ticks, soft enough to ignore." Every other word unchanged
from v2 (which trimmed "already", "just", and "That is the whole of it.").
"""

import os

TEXT = """You read all day, and no one reads you back.

So this is a small room, kept for one reader. A clock ticks, soft enough to ignore. The chair is the one that doesn't creak. On the table, tea gone lukewarm \u2014 still warm enough \u2014 and a window open wide enough for the night air to come in and cool the screen's glare.

Nothing here needs deciding. No score, no ranking, no next entry waiting. Sit a minute with the quiet you handed out all day, and let it be handed back.

When you return to the reading, may the words come slower, and kinder. Thank you for staying with them \u2014 and for staying, now, with this."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = TEXT.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
