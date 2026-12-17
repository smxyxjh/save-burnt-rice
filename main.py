"""Write the three-step burnt-rice rescue to /output/entry.txt."""

from pathlib import Path

ENTRY = """1. Do not stir: spoon only the pale top layer into a clean bowl, leaving every scorched grain and dark fleck behind in the pot.
2. Lay a slice of plain white bread on the saved rice, cover 5 minutes, then discard it - the bread pulls out most of the burnt smell.
3. Fluff gently with a fork and finish with a teaspoon of butter or a squeeze of lemon; serve at once so the grains stay separate, not steamed mushy."""


def main() -> None:
    steps = ENTRY.splitlines()
    if not all(step.startswith(f"{i}.") for i, step in enumerate(steps, 1)):
        raise ValueError("each rescue step must keep its number")
    if len(steps) != 3:
        raise ValueError(f"rescue must be exactly three steps, got {len(steps)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
