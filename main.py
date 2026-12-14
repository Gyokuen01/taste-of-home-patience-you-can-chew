"""Taste of Home: one line, one trick.

Writes the tournament-winning home recipe line to /output/entry.txt.
Pure standard library, no input, deterministic.
"""

import os

LINE = (
    "Nenek's beef rendang: toast 7 chilies till you cough, simmer 1kg "
    "beef in coconut milk 3 hours till it splits, turns mahogany, fogs "
    "the windows and fries in its own oil — patience you can chew."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
