"""Basic tools for cleaning and transforming data."""

from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def remove_duplicates[T](values: Iterable[T]) -> list[T]:
    """Return unique values in their original order."""
    return list(dict.fromkeys(values))


def remove_missing_values[T](values: Iterable[T | None]) -> list[T]:
    """Remove None values and blank strings."""
    return [
        value
        for value in values
        if value is not None and not (isinstance(value, str) and not value.strip())
    ]


def sort_values[T](values: Iterable[T], *, reverse: bool = False) -> list[T]:
    """Return values sorted in ascending order by default."""
    return sorted(values, reverse=reverse)
