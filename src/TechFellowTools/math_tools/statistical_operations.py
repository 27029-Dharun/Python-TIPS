"""Basic statistical operations using NumPy."""

import numpy as np


def _validate_values(values: np.ndarray) -> None:
    """Ensure the input contains at least one value."""
    if values.size == 0:
        msg = "Input must contain at least one value."
        raise ValueError(msg)


def calculate_mean(values: np.ndarray) -> float:
    """Return the arithmetic mean."""
    _validate_values(values)
    return float(np.mean(values))


def calculate_median(values: np.ndarray) -> float:
    """Return the median value."""
    _validate_values(values)
    return float(np.median(values))


def calculate_variance(values: np.ndarray) -> float:
    """Return the population variance."""
    _validate_values(values)
    return float(np.var(values))


def calculate_standard_deviation(values: np.ndarray) -> float:
    """Return the population standard deviation."""
    _validate_values(values)
    return float(np.std(values))


def calculate_range(values: np.ndarray) -> float:
    """Return the difference between the maximum and minimum values."""
    _validate_values(values)
    return float(np.max(values) - np.min(values))
