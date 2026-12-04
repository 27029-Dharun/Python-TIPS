"""."""


def is_prime(num: int) -> bool:
    """Checks if a Number is Prime.

    This function takes an integer as input and checks if the number is a
    prime number or not.

    Args:
        num (int): Integer to check
    Returns:
        bool: True if the number is prime, False otherwise
    """
    if num < 2:
        return False
    return all(num % i != 0 for i in range(2, int(num**0.5) + 1))


def filter_primes(arr: list[int]) -> list[int]:
    """Parses the array and filters prime numbers.

    This function takes an array of integers and filters out the prime numbers
    by calling another function is_prime()

    Args:
        arr (list[int]): Array of Integers

    Returns:
        list[int]: Array of integers(Prime numbers only)

    Raises:
        ValueError: If the input is not a list of integers.
    """
    return [is_prime(num) for num in arr]


"""Main method that gets input from user to filter primes.


"""
array = input("Enter the array of numbers: ").split()
a = [int(x) for x in array]

result = filter_primes(a)
