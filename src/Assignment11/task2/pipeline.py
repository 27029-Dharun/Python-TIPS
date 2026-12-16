"""Generates a pipeline with generator."""

from collections import Counter
from collections.abc import Generator, Iterable, Iterator


def tokenize(sentences: list) -> Generator[str]:
    """Tokenize the setence.

    Args:
        sentences (list): _description_

    Yields:
        Generator[str]: _description_
    """
    for word in sentences:
        yield from word.split(" ")


def remove_stop_words(words: Iterable[str]) -> Generator[str]:
    """Removes stopwords form the iterable.

    Args:
        words (Iterable[str]): _description_
    """
    stop_words = {"is", "the", "a", "an", "and", "in", "of", "to"}

    for word in words:
        if word not in stop_words:
            yield word


def count_frequency(words: Iterable[str]) -> Iterator[tuple[str, int]]:
    """Count the frequency of each unique word."""
    frequency = Counter(words)

    yield from frequency.items()


if __name__ == "__main__":
    sentences = [
        "Python is a programming language",
        "Python is easy to learn",
        "Python programming is powerful",
        "The language is easy to understand",
    ]

    tokens = tokenize(sentences)
    filtered_words = remove_stop_words(tokens)
    word_frequencies = count_frequency(filtered_words)

    for word, frequency in word_frequencies:
        print(f"{word}: {frequency}")
