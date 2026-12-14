"""What Your Phone Battery Really Thinks of You entry.

One line, twenty-five words or fewer, in the voice of a phone
battery down to its last three percent: a single witnessed
causal chain (a sunset filmed and never rewatched, then the
flashlight spent hunting a charger) ending in a physical
reveal. Deadpan witness, not a complaint stack.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "I'm at 3% because you filmed a sunset you'll never rewatch, "
    "then used my flashlight to find the charger you were sitting on."
)

DEFAULT_OUTPUT_DIR = Path("/output")


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else DEFAULT_OUTPUT_DIR
    return base / "entry.txt"


def check_gate(text: str) -> None:
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only
    # white space. Brief: one line of 25 words or fewer.
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be one line"
    assert len(text.split()) <= 25, len(text.split())


def write_entry() -> None:
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
