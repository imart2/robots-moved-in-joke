"""Write one single-line joke about robots taking over everyday life.

The joke is a fixed, deterministic string: a robot vacuum that maps the
house, finds the mess under the bed, and files it under 'evidence'.
It is written to /output/entry.txt exactly as the competition requires.
"""

import os

LINE = (
    "Our robot vacuum mapped the house, found the mess under my bed, "
    "and filed it under 'evidence'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.strip() == LINE and LINE.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
