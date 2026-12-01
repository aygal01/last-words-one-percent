#!/usr/bin/env python3
"""Last words at 1% battery.

Prints a single line: the dying words of a device (or its owner)
as the battery hits 1%. Deterministic, stdlib only, no I/O beyond
one line on stdout.
"""

MAX_CHARS = 150


def last_words() -> str:
    """Return the one line, guaranteed to fit the length limit."""
    parts = [
        "Tell my charger I loved her.",
        "Tell Wi-Fi... actually, don't bother - I'm already gone.",
    ]
    line = " ".join(part.strip() for part in parts if part.strip())
    if len(line) > MAX_CHARS:
        line = line[: MAX_CHARS - 3].rstrip() + "..."
    return line


def main() -> None:
    print(last_words())


if __name__ == "__main__":
    main()
