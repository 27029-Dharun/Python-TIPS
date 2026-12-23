"""This module contains functions for various data type manipulations and evaluations."""


def reverse_words(sentence: str) -> str:
    """Reverses the order of characters in each word of a given sentence.

    Args:
        sentence (str): The input sentence.

    Returns:
        str: The sentence with each word reversed.
    """
    words = sentence.split()

    for i in range(len(words)):
        words[i] = words[i][::-1]

    return " ".join(words)


def solve_quad(a: float, b: float, c: float) -> tuple:
    """Solves a quadratic equation of the form ax^2 + bx + c = 0.

    Args:
        a (float): The coefficient of x^2.
        b (float): The coefficient of x.
        c (float): The constant term.

    Returns:
        tuple: A tuple containing the roots of the quadratic equation.
    """
    discriminant = b**2 - 4 * a * c

    if discriminant < 0:
        return (None, ...)
    if discriminant == 0:
        return (-b / (2 * a), -b / (2 * a))
    root1 = (-b + discriminant**0.5) / (2 * a)
    root2 = (-b - discriminant**0.5) / (2 * a)
    return (root1, root2)


def evaluate_condition(*, a: bool, b: bool, c: bool) -> bool:
    """Evaluates a logical condition based on the truth values of three boolean variables.

    Args:
        a (bool): The first boolean variable.
        b (bool): The second boolean variable.
        c (bool): The third boolean variable.

    Returns:
        bool: The result of the logical evaluation.
    """
    if a is None or b is None or c is None:
        msg = "a, b, and c must all be provided"
        raise ValueError(msg)

    return (a and b) or (b and c) or (a and c)


def divide(a: int, b: int) -> float:
    """Divides two integer.

    Args:
        a (int): The integer number to divide.
        b (int): The integer divisor.

    Returns:
        float: The result of the division.
    """
    return a / b


def main() -> None:
    """Run sample demonstrations."""
    print("Reversed words: ", reverse_words("Hello World"))
    print("Solutions to quadratic equation: ", solve_quad(a=1, b=-3, c=2))
    print(
        "Evaluation of condition (True, False, True): ",
        evaluate_condition(a=True, b=False, c=True),
    )
    print(
        "Evaluation of condition (True, False, False): ",
        evaluate_condition(a=True, b=False, c=False),
    )


if __name__ == "__main__":
    main()
