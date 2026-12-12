"""Write the wallet's one honest line to /output/entry.txt."""

import os

LINE = (
    "Yesterday I held a whole salary. Today I hold a $14 candle "
    "called 'Financial Peace.' It smells like neither."
)


def main() -> None:
    # Gate: one line, 1-200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
