"""Analyze dates and repeated words in War and Peace."""

import re
from collections import Counter


def extract_dates(text: str) -> None:
    """Extract and count dates in different formats.

    Args:
        text (str): The text to search from.
    """
    month = (
        r"January|February|March|April|May|June|"
        r"July|August|September|October|November|December"
    )

    patterns = {
        "DD-MM-YYYY": r"\b\d{2}-\d{2}-\d{4}\b",
        "MM/DD/YYYY": r"\b\d{2}/\d{2}/\d{4}\b",
        "Month DD, YYYY": rf"\b(?:{month}) \d{{1,2}}, \d{{4}}\b",
        "DD Month YYYY": rf"\b\d{{1,2}} (?:{month}) \d{{4}}\b",
    }

    for date_format, pattern in patterns.items():
        compiled_pattern = re.compile(pattern, re.IGNORECASE)
        matches = compiled_pattern.findall(text)

        print(f"{date_format}: {len(matches)}")


def find_repeated_phrases(text: str) -> None:
    """Find the ten most frequently repeated words or phrases.

    Args:
            text (str): The text to search from.
    """
    pattern = re.compile(
        r"\b(\w+(?:[ \t]+\w+){0,2})[ \t]+\1\b",
        re.IGNORECASE,
    )

    matches = pattern.findall(text)

    counts = Counter(match.lower() for match in matches)

    for phrase, count in counts.most_common(10):
        print(f"{phrase}: {count}")


def main() -> None:
    """Read and analyze War and Peace."""
    file_path = "war_and_peace.txt"

    text = file_path.read_text(encoding="utf-8")

    print("Date Analysis:")
    extract_dates(text)

    print("\nRepeated Words and Phrases:")
    find_repeated_phrases(text)


if __name__ == "__main__":
    main()
