"""Demonstrates the recursion concepts."""

from math import isqrt

MIN_PRIME = 2


def is_prime(number: int) -> bool:
    """Check if a number is prime.

    Args:
        number (int): The number to check.

    Returns:
        bool: True if the number is prime; otherwise, false.
    """
    if number < MIN_PRIME:
        return False

    return all(number % divisor != 0 for divisor in range(2, isqrt(number) + 1))


def generate_primes(
    n: int,
    current: int = 2,
    primes: tuple[int, ...] = (),
) -> tuple[int, ...]:
    """Generates the first n prime numbers.

    Args:
        n (int): The number of prime number reuired.
        current (int, optional): The current number to check. Defaults to 2.
        primes (tuple[int, ...], optional): The tuple with prime number. Defaults to ().

    Returns:
        tuple[int, ...]: The tuple with prime numebers.
    """
    if n <= 0:
        return primes

    if len(primes) == n:
        return primes

    if is_prime(current):
        return generate_primes(n, current + 1, (*primes, current))

    return generate_primes(n, current + 1, (primes))


if __name__ == "__main__":
    print(generate_primes(12))
