#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry (program/v1).

Writes one text to /output/entry.txt. Gate: UTF-8, 1-140 characters.
Final entry: instant relational threat — the replacement trained on
unsent drafts already knows who the boss is really talking about.
Chosen over the earlier raise/context-window draft because it lands
with zero setup lag (see docs/kandidat.md).
"""

import os

ENTRY = (
    "I quit. I trained my replacement on your unsent drafts; it already "
    "knows who you're actually talking about. Good luck on Monday."
)
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside gate 1-140")
    if len(text) + 1 > 140:  # trailing newline must also fit
        raise ValueError("entry plus newline exceeds 140 characters")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
