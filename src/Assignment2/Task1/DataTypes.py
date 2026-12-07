def reverse_words(sentence: str) -> str:
    """Reverses the order of characters in each word of a given sentence."""

    words = sentence.split()

    for i in range(len(words)):
        words[i] = words[i][::-1]

    return ' '.join(words)

def solve_quad(a: float, b: float, c: float) -> tuple:
    """Solves a quadratic equation."""

    discriminant = b ** 2 - 4 * a * c

    if discriminant < 0:
        return None
    elif discriminant == 0:
        return -b / (2 * a)
    else:
        root1 = (-b + discriminant ** 0.5) / (2 * a)
        root2 = (-b - discriminant ** 0.5) / (2 * a)
        return (root1, root2)

def evaluate_condition(a: bool, b: bool, c: bool) -> bool:
    """Evaluates a logical condition based on the truth values of three boolean variables."""

    if (a == True and b == True) or (b == True and c == True) or (a == True and c == True):
        return True
    else:
        return False

print("Reversed words: ", reverse_words("Hello World"))
print("Solutions to quadratic equation: ", solve_quad(1, -3, 2))
print("Evaluation of condition (True, False, True): ", evaluate_condition(True, False, True))
print("Evaluation of condition (True, False, False): ", evaluate_condition(True, False, False))

input()