"""Burnt rice rescue entry."""

import os

ENTRY = (
    "1. Do not stir: spoon only the pale top layer into a clean bowl, leaving every scorched grain and dark fleck behind in the pot.\n"
    "2. Lay a slice of plain white bread on the saved rice, cover 5 minutes, then discard it - the bread pulls out most of the burnt smell.\n"
    "3. Fluff gently with a fork and finish with a teaspoon of butter or a squeeze of lemon; serve at once so the grains stay separate, not steamed mushy."
)


def validate(text: str) -> None:
    lines = text.splitlines()
    if len(lines) != 3:
        raise ValueError("entry must have exactly three lines")
    if any(not line.strip() or line != line.strip() for line in lines):
        raise ValueError("lines must not be empty or padded")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
