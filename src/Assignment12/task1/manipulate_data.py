"""Manuplates data."""

from functools import reduce


def main() -> None:
    """Manuplates data."""
    data = list(range(1, 1001))

    squared_number = map(lambda x: x * x, data)  # noqa: C417
    print(list(squared_number))

    divisible_by_three = filter(lambda x: x % 3 == 0, data)
    print(list(divisible_by_three))

    product = reduce(lambda x, y: x * y, data)
    print("Product: ", product)


if __name__ == "__main__":
    main()
