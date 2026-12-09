"""Expression evaluation."""


def expression_evaulation() -> None:
    """Executes the expression and displays the output."""
    result = (10 + 20 * 4) * 10  # () - executes first.
    print(result)

    result = 10 + 20 * 4 * 10
    print(result)

    result = 3**2**3  # Executes from right to left.
    print(result)

    result = (3**2) ** 3  # Executes () first.
    print(result)


if __name__ == "__main__":
    expression_evaulation()
