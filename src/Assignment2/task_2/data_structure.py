"""Consists of the list and dictionary operations."""

from typing import Any


def filter_primes(numbers: list[int]) -> list[int]:
    """Filters the prime numbers in the list.

    Args:
        numbers (list[int]): The input list of integers.

    Returns:
        list[int]: The list of prime numbers.
    """
    return [num for num in numbers if is_prime(num)]


def is_prime(n: int) -> bool:
    """Checks if the number is prime.

    Args:
        n (int): The number to check.

    Returns:
        bool: True if the number is prime, False otherwise.
    """
    if n <= 1:
        return False

    for i in range(2, int(n**0.5) + 1):  # noqa: SIM110
        if n % i == 0:
            return False
    return True


def invert_dict(input_dict: dict[Any, Any]) -> dict[Any, list[Any]]:
    """Inverts a dictionary, swapping keys and values. If multiple keys have the same value.

    They are grouped into a list.

    Args:
        input_dict (dict[Any, Any]): The input dictionary.

    Returns:
        dict[Any, list[Any]]: The inverted dictionary.
    """
    inverted_dict = {}

    for key, value in input_dict.items():
        if value not in inverted_dict:
            inverted_dict[value] = []
        inverted_dict[value].append(key)

    return inverted_dict


def main() -> None:
    """Run sample demonstrations."""
    print("List of primes: ", filter_primes([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
    print("Inverted dictionary: ", invert_dict({"a": 1, "b": 2, "c": 1, "d": 2}))


if __name__ == "__main__":
    main()
