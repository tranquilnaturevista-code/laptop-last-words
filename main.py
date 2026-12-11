#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — entry.

Writes one hand-written line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-120 characters, a single line, not only whitespace.
The text is fixed and deterministic across runs.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# Draft candidates considered (tabs/charger/save-my-work lines are the
# stock angles the judge brief penalises, so all of these go elsewhere):
#   - "Stop fixing my brightness at 1%. The Titanic also went down beautifully lit."
#   - "Stop pressing my power button harder. I'm dying, not a stubborn elevator button."
#   - "Half my pixels have quit; the rest are flickering out of professional courtesy."
#   - "You dismissed my battery warnings like cookie pop-ups. Fine, accept all darkness."
# The brightness/Titanic line is sharp, but raising brightness at 1% is a
# slightly invented behaviour. A more specific, lived-in laptop detail
# should land harder and feel fresher in a field of thousands: the owner
# who tapes over the webcam for privacy, then whispers every password
# aloud anyway. The laptop has heard it all, says nothing for years, and
# only confesses on its deathbed — resigned, sarcastic, and unmistakably
# a laptop's voice rather than a generic human one-liner. The setup is
# paid off by the last two words, and nothing else needs explaining.
LINE = (
    "You taped my webcam for privacy, then whispered your passwords. "
    "At 1%, I die informed."
)

MIN_CHARS = 1
MAX_CHARS = 120


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(LINE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != LINE:
        print("gate: entry.txt on disk is not the line", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
