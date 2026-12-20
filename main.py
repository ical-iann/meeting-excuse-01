"""Meeting Excuse: write the one-line excuse to /output/entry.txt."""

import os

LINE = "Sorry, I prepared so hard for the meeting that I accidentally attended the preparation instead."
MAX_CHARS = 500
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Reject anything that is not a single, non-blank line.

    Keeping this strict prevents a stray newline or padding from
    silently changing the submitted entry text.
    """
    if line != line.strip() or not line:
        raise ValueError("LINE must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"LINE exceeds {MAX_CHARS} characters")
    if not line.split():
        raise ValueError("LINE must contain at least one word")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: entry.txt holds exactly LINE (95 chars).
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
