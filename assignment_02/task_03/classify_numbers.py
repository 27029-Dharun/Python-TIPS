"""."""


def classify_number(n: int) -> str:
    """Classifies the nature of a number.

    Checks the nature of the number and returns Positive, Negative or Zero

    Args:
        n (int): Number to be analyzed

    Returns:
        (str) : Nature of the number

    Raises:
        ValueError: Raised if the input is not an integer
    """
    return "positive" if n > 0 else "negative" if n < 0 else "zero"


classify_number(int(input("Enter a number: ")))
