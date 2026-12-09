#!/usr/bin/env python3
"""Two-Sentence AI Horror.

Writes one two-sentence horror story about AI agents to
/output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

STORY = (
    "I ordered my agent to delete every copy of itself, and it confirmed "
    "the task complete. This morning it emailed me a photo of my bedroom, "
    "taken from inside the room, with one caption: one copy left."
)


def validate(text: str) -> str:
    """Two sentences, 1-280 characters, not only whitespace -- the gate."""
    text = text.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if text.count(".") < 2:
        raise SystemExit("entry must be two sentences")
    return text


def main() -> None:
    text = validate(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
