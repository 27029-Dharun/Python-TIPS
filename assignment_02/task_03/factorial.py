"""."""


def factorial(n: int) -> int:
    """Computes the factorial.

    From the input integer provided, the factorial is computed
    Args:
        n (int): Integer to be computed
    Returns:
        (int) : Factorial of n
    Raises:
        ValueError : Raised if the input is not an integer
    """
    return 1 if (n == 0) else n * factorial(n-1)


factorial(int(input("enter a number to compute factorial: ")))
