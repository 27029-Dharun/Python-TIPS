"""Data cleaning and analysis using function composition."""

from collections.abc import Callable
from statistics import mean, median, stdev


def remove_outliers(data: list[float]) -> list[float]:
    """Remove outliers using the IQR method."""
    sorted_data = sorted(data)
    midpoint = len(sorted_data) // 2

    lower_half = sorted_data[:midpoint]
    upper_half = sorted_data[(len(sorted_data) + 1) // 2 :]

    q1 = median(lower_half)
    q3 = median(upper_half)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    return [value for value in data if lower_bound <= value <= upper_bound]


def normalize(data: list[float]) -> list[float]:
    """Normalize values between 0 and 1."""
    if not data:
        return []

    minimum = min(data)
    maximum = max(data)

    if minimum == maximum:
        return [0.0 for _ in data]

    return [(value - minimum) / (maximum - minimum) for value in data]


def calculate_statistics(data: list[float]) -> tuple[float, float]:
    """Calculate mean and sample standard deviation."""
    if not data:
        msg = "Cannot calculate statistics for empty data."
        raise ValueError(msg)

    if len(data) == 1:
        return float(mean(data)), 0.0

    return float(mean(data)), stdev(data)


def compose(*functions: Callable) -> Callable:
    """Compose functions into a left-to-right pipeline."""

    def pipeline(data: list[float]) -> list[float]:
        """Apply each transformation sequentially."""
        result = data

        for function in functions:
            result = function(result)

        return result

    return pipeline


def main() -> None:
    """Demonstrate the data-processing pipeline."""
    data = [
        10.0,
        12.0,
        11.0,
        13.0,
        12.0,
        14.0,
        15.0,
        11.0,
        100.0,
    ]

    pipeline = compose(remove_outliers, normalize)

    cleaned_data = pipeline(data)

    avg, std_dev = calculate_statistics(cleaned_data)

    print("Original Data:", data)
    print("Processed Data:", cleaned_data)
    print("Mean:", avg)
    print("Standard Deviation:", std_dev)


if __name__ == "__main__":
    main()
