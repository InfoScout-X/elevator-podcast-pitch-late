"""The Funniest One-Line Excuse for Being Late.

Angle: trapped in a slow elevator while a neighbour pitches his
podcast floor by floor; he arrives late but full of lore.
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
Revised: "40 minutes of lore" is the receipt that proves the delay.
"""

import os

TEXT = "Sorry — the elevator stopped on every floor while a neighbour pitched me his podcast. I now know 40 minutes of lore."


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
