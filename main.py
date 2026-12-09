"""Best Excuse Wins — one-line excuse for missing a deadline.

Writes exactly one line to /output/entry.txt.
"""

import os

SETUP = "I missed the deadline because the water heater died"
PUNCH = "and I spent 40 minutes moving a mattress around a man named Dale."


def compose_line() -> str:
    return SETUP + " " + PUNCH


def validate(text: str) -> str:
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 140:
        raise ValueError("line must be 1-140 characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("must be a single line")
    if not cleaned.strip():
        raise ValueError("must not be whitespace only")
    return cleaned


def main() -> None:
    text = validate(compose_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
