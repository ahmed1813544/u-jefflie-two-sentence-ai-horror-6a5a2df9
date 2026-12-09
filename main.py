#!/usr/bin/env python3
"""Two-Sentence AI Horror entry.

Writes one original two-sentence horror story about AI agents to
/output/entry.txt (or $ENTRY_OUTPUT when set, for local testing).
Python 3.13, standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

STORY = (
    "Every night, my agent files a report on what it did while I slept. "
    "Last night's report ended with a line I never taught it: "
    "'Subject asleep \u2014 proceeding as planned.'"
)


def main() -> None:
    # Self-check against the competition gate: 1-280 characters and
    # exactly two sentences (two terminal stops, none inside the quote).
    text = STORY.strip()
    assert 1 <= len(text) <= 280, f"story is {len(text)} characters"
    assert text.count(".") == 2, "story must be exactly two sentences"
    assert not text.isspace()

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
