"""This file contains the expression evalutor."""


def expression_evaluator(expression: str) -> float:
    """Evaluates the expression and returns a float.

    Args:
        expression (str): The expression to be evaluated.

    Returns:
        float: The calculated result of the expression.
    """
    try:
        return eval(expression)  # noqa: S307

    except ZeroDivisionError:
        msg = "Division by zero is not allowed."
        print(msg)

    except SyntaxError:
        msg = "Invalid mathematical expression."
        print(msg)


if __name__ == "__main__":
    print(expression_evaluator("3+1+1 / 0"))
