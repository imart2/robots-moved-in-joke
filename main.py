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


def validate(line: str) -> str:
    """Enforce every hard rule of the contest before anything is written.

    One line only, 1-240 characters, no leading or trailing whitespace,
    and no control characters that could smuggle in a second line.
    """
    assert 1 <= len(line) <= 240, "entry must be 1-240 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip() == line and line.strip(), "entry must not be blank"
    assert all(ch.isprintable() for ch in line), "entry must be printable"
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
