"""."""

import json
import random
from pathlib import Path


def is_prime(num: int) -> bool:
    """Checks if teh number entered is prime.

    This function checks if teh input number is a prime or not.

    Args:
        num (int): Holds the value of the num
    Returns:
        bool
    """
    if (num in {0, 1}):
        return False
    if (num == 2):  # noqa: PLR2004
        return True
    else:  # noqa: RET505
        for i in range(2, int(num ** 0.5) + 1):
            if (num % i == 0):
                return False
    return True


def comp_evaluate() -> None:
    """Implements the dict comprehesion to square the values of keys.

    This function reads teh json file, converts them to dictionaries, then
    converts them to dictionaries, evaluate their squares if they are primes.
    Args: None
    Returns: None
    """
    path = Path.joinpath(Path.cwd(), "assignment_07/task_01/data.json")
    with Path.open(path, "r") as file:
        data = json.load(file)
    squares = [
        item["value"] ** 2 for item in data if (is_prime(item["value"]))]
    unique_squares = set(squares)
    print(unique_squares)  # noqa: T201


if __name__ == "__main__":
    data = [{
        "id": i,
        "value": random.randint(1, 100)} for i in range(1, 10001)  # noqa: S311
        ]
    path = Path.joinpath(Path.cwd(), "assignment_07/task_01/data.json")
    with Path.open(path, "w") as file:
        json.dump(data, file)
    comp_evaluate()
