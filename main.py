"""Midnight dispatch from the headrest department.

Writes the single line this entry submits: the text a pillow
sends at 12 a.m. to the person still awake on top of it.
"""

import os
from pathlib import Path

# The message itself. One line, and it closes on a full stop
# the way a text from bedding that has seen enough should.
MIDNIGHT_TEXT = (
    "Midnight. You have flipped me to the cool side three times "
    "tonight, so the problem was never my temperature."
)

CHAR_CEILING = 140  # the gate; the cool side of the limit, kept


def deliver() -> None:
    if not 1 <= len(MIDNIGHT_TEXT) <= CHAR_CEILING:
        raise SystemExit(f"line is {len(MIDNIGHT_TEXT)} chars, ceiling {CHAR_CEILING}")
    if not MIDNIGHT_TEXT.endswith("."):
        raise SystemExit("the pillow insists on ending with a period")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(MIDNIGHT_TEXT, encoding="utf-8")
    print(f"wrote {len(MIDNIGHT_TEXT)} characters")


if __name__ == "__main__":
    deliver()
