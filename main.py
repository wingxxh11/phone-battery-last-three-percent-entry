"""What Your Phone Battery Really Thinks of You.

One sentence from a battery sitting at three percent. It
does not rant or list grievances; it reports a single
moment it had to live through, flatly, the way a witness
recites what happened.

The owner asked the phone whether it was raining. At that
exact moment the phone itself was out in the rain, getting
wet, spending its last charge to answer a question its own
soggy screen already answered. That is the whole charge:
the battery was used as a weather service by someone who
could have looked up, while the evidence was landing on
the device being asked.

The reversal is saved for the final words. "Asked me if
it was raining" sounds like a small, harmless query until
"while I was getting rained on" turns it into proof the
answer was never needed -- and the battery paid for it
anyway.
"""

import os
from pathlib import Path


# Kept deliberately plain. A fancier verb for the question
# would soften the deadpan, and any extra clause after the
# ending would explain a joke that lands better unexplained.
# The line stops right at the reversal so the last image --
# the phone itself in the rain -- is what lingers.
ENTRY_TEXT = (
    "I'm at 3% because you asked me if it was raining "
    "while I was getting rained on."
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


def write_entry() -> None:
    """Validate the line, then write it to the output file."""
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
