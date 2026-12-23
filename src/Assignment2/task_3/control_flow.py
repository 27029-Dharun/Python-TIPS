"""Consists of the control flow operations."""


def classify_number(number: int) -> str:
    """Classifies the number as the positive, negative or zero.

    Args:
        number (int): The number to classify.

    Returns:
        str: The classification of the number.
    """
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"


def factorial(n: int) -> int:
    """Calculates the factorial of the number.

    Args:
        n (int): The number to calculate the factorial for.

    Raises:
        ValueError: If the number is negative.

    Returns:
        int: The factorial of the number.
    """
    if n < 0:
        msg = "Can't find factorial for negative numbers."
        raise ValueError(msg)
    if n in {0, 1}:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main() -> None:
    """Run sample demonstrations."""
    print("The number 10 is: ", classify_number(10))
    print("Factorial of 5: ", factorial(5))
    print("Factorial of 7: ", factorial(7))


if __name__ == "__main__":
    main()
