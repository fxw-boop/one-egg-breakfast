"""One Egg, One Seriously Upgraded Breakfast.

A single technique that turns one humble egg into a breakfast worth
remembering, in one plain-text line. The program writes that line to
/output/entry.txt, where the make.fun scorer reads it.
"""

from pathlib import Path

TECHNIQUE = (
    "Baste one egg in foaming brown butter until the edges crisp "
    "like lace and the yolk stays glossy gold: nutty, rich, and "
    "suddenly far too good for a Tuesday."
)
MAX_LENGTH = 199
OUTPUT = Path("/output/entry.txt")


def gate_check(text: str) -> None:
    """Fail loudly if the line would miss the scorer's gate."""
    if not text or text.isspace():
        raise ValueError("entry is empty")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry runs {len(text)} chars, gate is {MAX_LENGTH}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one clean line, no stray whitespace")


def main() -> None:
    gate_check(TECHNIQUE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TECHNIQUE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
