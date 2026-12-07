def classify_number(number: int) -> str:
    """Classifies a number as positive, negative, or zero."""

    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

def factorial(n: int) -> int:
    """Calculates the factorial of a non-negative integer."""

    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

print("The number 10 is: ", classify_number(10))
print("Factorial of 5: ", factorial(5))
print("Factorial of 7: ", factorial(7))

input()