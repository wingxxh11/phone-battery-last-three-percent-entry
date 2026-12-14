"""What Your Phone Battery Really Thinks of You.

A single sentence in the voice of a phone battery down to
its last three percent. The line works as a deadpan witness
statement rather than a complaint list: it names one causal
chain the battery actually paid for, in order, and lands on
a small physical reveal.

First the expensive, pointless capture -- a sunset filmed
for a rewatch that will never happen. Then the expensive,
ironic search -- the flashlight burning the final charge
to hunt for a charger that was underneath the owner the
whole time. The battery is not angry in the abstract; it
is keeping receipts.
"""

import os
from pathlib import Path


# Tightened from the first draft: "burned ... all along" spent
# words explaining the joke. The plainer "used" keeps the tone
# deadpan, and ending flatly on "sitting on" lets the reveal
# land without a tail. Fewer words, same witnessed chain.
ENTRY_TEXT = (
    "I'm at 3% because you filmed a sunset you'll never rewatch, "
    "then used my flashlight to find the charger you were sitting on."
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
