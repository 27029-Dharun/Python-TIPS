"""."""


def evaluate(stack: list[int], ch: str, num: int) -> None:
    """Evaluate the operation.

    This function computes the operation after identifying based on the
    appropriate precedence

    Args:
        stack (list[int]): List of integers which is finally added to compute
    the output
        ch (str): Chooses the operation to be performed based on the sign
        num (int): Number added to the stack array to find the sum

    Returns: None

    """
    if ch == "+":
        stack.append(num)
    elif ch == "-":
        stack.append(-1 * num)
    elif (ch == "*"):
        stack[-1] *= num
    else:
        stack[-1] = int(stack[-1]/num)


def expression_evaluator(str_in: str) -> int:
    """Computes mathematical expression string to returns the computed integer.

    This function returns the computed integer from the mathematical expression
    string.

    Args:
        str_in (str): Mathematical string expression

    Return:
        (int): Computed integers
        a+b-c*d

    Raises:
        ValueError: If alphabets are passed instead of numbers, error raised
    """
    if any(i not in "0123456789+-/*" for i in str_in):
        return None
    stack = []
    num = 0
    prev_op = "+"
    for ch in enumerate(str_in):
        if (ch.isnumeric()):
            num = num * 10 + int(ch)
        if ch in "+-/*":
            evaluate(stack, prev_op, num)
            prev_op = ch
            num = 0
    evaluate(stack, prev_op, num)
    return sum(stack)


expression_evaluator("22+3*4-5")
