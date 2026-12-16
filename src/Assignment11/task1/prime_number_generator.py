"""Generates the prime number."""

from collections.abc import Generator

MIN_PRIME = 2


def prime_number_generator(start: int, end: int) -> Generator[int, None, None]:
    """Generates the prime number from the start index to the end index.

    Args:
        start (int): The start number to start with.
        end (int): The end range to stop at.
    """
    for num in range(start, end + 1):
        if num < MIN_PRIME:
            continue

        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            yield num


if __name__ == "__main__":
    for prime in prime_number_generator(1, 100):
        print(prime)
