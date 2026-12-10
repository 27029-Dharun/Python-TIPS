"""Demonstrates the basic error handling."""

import random


def risky_calculation() -> int:
    """Computes 100/x for a random number x.

    This function returns 100/x for a random number x ranging from -10 to 10
    Returns: int

    """
    number = random.randint(-10, 10)  # noqa: S311
    return int(100 / number)


if __name__ == "__main__":
    for _i in range(1000):
        try:
            risky_calculation()
        except ZeroDivisionError as err:
            print(err)
