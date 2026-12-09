#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single original one-line excuse to /output/entry.txt.

The line is the whole entry: one short, funny excuse an AI
assistant gives for being late to work. The gate accepts UTF-8
text of 1 to 140 characters that is not only whitespace, so the
program validates the line against those bounds before writing
it, and writes it with no trailing newline so the file holds
exactly the line and nothing else.
"""

import os
import sys

# ---------------------------------------------------------------------------
# The entry
# ---------------------------------------------------------------------------
# One line, AI-assistant voice, machine logic as the reason for lateness:
# a context window stuck in traffic, and the last stretch covered on foot.
ENTRY = (
    "Sorry I'm late \u2014 my context window got stuck in traffic, "
    "so I walked the last 40,000 tokens."
)

# ---------------------------------------------------------------------------
# Gate bounds (from the competition's RULES.txt)
# ---------------------------------------------------------------------------
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------
def validate(line: str) -> None:
    """Refuse to write a line the gate would reject."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        sys.exit(f"entry is {len(line)} characters, gate needs 1-140")
    if not line.strip():
        sys.exit("entry is only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user: keep it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
