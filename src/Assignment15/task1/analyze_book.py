"""Validate email addresses, phone numbers, URLs, and IPv4 addresses."""

import re
from collections import Counter
from pathlib import Path


def analyze_book(text: str) -> None:
    """Analyze the book text.

    Args:
        text (str): The text to analyze.
    """
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    unique_words = set(words)

    word_count = Counter(words)
    top_50 = word_count.most_common(50)

    sentences = re.split(r"[.!?]+", text)

    war_sentences = []
    peace_sentences = []

    for sentence in sentences:
        if re.search(r"\bwar\b", sentence, re.IGNORECASE):
            war_sentences.append(sentence.strip())

        if re.search(r"\bpeace\b", sentence, re.IGNORECASE):
            peace_sentences.append(sentence.strip())

    direct_speech = re.findall(r'"(.*?)"', text, re.DOTALL)

    print("===== WAR AND PEACE ANALYSIS =====")

    print("\nTotal words:", len(words))
    print("Unique words:", len(unique_words))

    print("\nTop 50 most frequent words:")
    for word, count in top_50:
        print(word, ":", count)

    print("\nSentences containing 'war':", len(war_sentences))
    print("Sentences containing 'peace':", len(peace_sentences))

    print("\nTotal direct speech instances:", len(direct_speech))


def main() -> None:
    """Read the book and analyze its contents."""
    file_path = Path(r"src\Assignment15\war_and_peace.txt")
    text = file_path.read_text(encoding="utf-8")

    analyze_book(text)


if __name__ == "__main__":
    main()
