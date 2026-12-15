"""Basic tools for cleaning and transforming data."""

from collections.abc import Iterable
from typing import Protocol, Self


class _SupportsRichComparison(Protocol):
    """Protocol for values that can be ordered by less-than comparisons."""

    def __lt__(self, other: Self, /) -> bool: ...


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


def sort_values[T: _SupportsRichComparison](
    values: Iterable[T],
    *,
    reverse: bool = False,
) -> list[T]:
    """Return values sorted in ascending order by default."""
    return sorted(values, reverse=reverse)
