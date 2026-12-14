"""What Your Phone Battery Really Thinks of You.

One sentence from a battery sitting at three percent. It
does not rant or list grievances; it reports a single
moment it had to live through, flatly, the way a witness
recites what happened.

The owner deleted social media for their health. A grand
gesture, announced like a resignation. Then, on the same
phone, through a browser, the same videos played anyway.
Nothing was given up; only the doorway changed. The
battery paid for the announcement and for the relapse,
which is why its testimony is so flat.

The reversal is saved for the final words. "Deleted
social media for your health" sounds like discipline
until "through a browser" reveals the detox was only
a change of entrance -- and the battery funded both.
"""

import os
from pathlib import Path


# Kept deliberately plain. Naming the app would date the
# line and narrow it; "social media" is the owner's own
# grand phrase, and "through a browser" is the small,
# damning detail. No clause after the ending: the joke
# lands better unexplained, with the browser door ajar.
ENTRY_TEXT = (
    "I'm at 3% because you deleted social media for your "
    "health, then watched the same videos through a browser."
)

DEFAULT_OUTPUT_DIR = Path("/output")


def output_path() -> Path:
    """Resolve where entry.txt goes.

    The grader expects /output/entry.txt. MAKEFUN_OUTPUT_DIR
    overrides the directory so the exact same code path can
    be exercised locally without writing to /output.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else DEFAULT_OUTPUT_DIR
    return base / "entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly if the line ever drifts outside the gate.

    Gate: UTF-8 text of 1 to 200 characters, not only white
    space. Brief: one line, 25 words or fewer, single
    sentence. Checking here means a future edit that breaks
    any of those stops the program instead of silently
    shipping an invalid entry.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    word_count = len(text.split())
    if word_count > 25:
        raise ValueError(f"entry must be <=25 words, got {word_count}")
    # Single sentence: exactly one terminal period, at the end.
    # The "3%" carries no period, so a second one would mean
    # a second sentence has crept in.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in '.'")


def write_entry() -> None:
    """Validate the line, then write it to the output file."""
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
