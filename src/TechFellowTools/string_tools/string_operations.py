"""Basic string operations."""


def reverse_string(text: str) -> str:
    """Return the string in reverse order."""
    return text[::-1]


def count_vowels(text: str) -> int:
    """Count vowels in a string, ignoring case."""
    return sum(character.lower() in "aeiou" for character in text)


def is_palindrome(text: str) -> bool:
    """Check whether text is a palindrome, ignoring spaces and case."""
    normalized = "".join(character.lower() for character in text if character.isalnum())
    return normalized == normalized[::-1]


def count_words(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word."""
    return text.title()
