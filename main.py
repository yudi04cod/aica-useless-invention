"""Aica Useless Invention - make.fun entry.

Writes a single one-line pitch for a completely useless everyday
invention (200 characters or fewer) to /output/entry.txt.
Python standard library only.
"""

import os

ENTRY = (
    "Investors, meet the ToastAlarm: a toaster that only pops up after "
    "you've left for work, so your toast is always ready \u2014 just "
    "never for you."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the entry before writing: non-empty, one line, <= 200 chars."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
