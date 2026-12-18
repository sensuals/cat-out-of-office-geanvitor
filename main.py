"""Cat's Out-of-Office entry for make.fun.

Writes one line to /output/entry.txt: the out-of-office auto-reply
a cat leaves while its human is on vacation.
"""

import os

ENTRY = (
    "Automatic reply: I hid the passport under the rug to cancel "
    "this vacation. My human found it and left anyway. "
    "We are both disappointed."
)


def checked_line(text: str) -> str:
    """Return the entry line after checking the gate shape.

    The gate wants UTF-8 text of 1 to 200 characters, one line,
    not only whitespace.
    """
    line = text.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = checked_line(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
