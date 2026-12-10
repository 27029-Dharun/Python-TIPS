"""Transforms the data from the json file."""

import json
import math
import random
from pathlib import Path

FILE_PATH = Path("jsonfile.json")


def generate_json_file() -> None:
    """Generates a json file with random data."""
    if FILE_PATH.exists():
        print(f"{FILE_PATH} already exists. Skipping generation.")
        return

    data = [{"id": i, "value": random.randint(1, 100)} for i in range(1, 10001)]  # noqa: S311
    json.dump(data, Path.open(FILE_PATH, "w"))


def is_prime(number: int) -> bool:
    """Checks if the number is prime.

    Args:
        number (int): The number to validate.

    Returns:
        bool: True if the number is true; otherwise, false.
    """
    if number <= 1:
        return False
    return all(number % i != 0 for i in range(2, int(math.sqrt(number)) + 1))


if __name__ == "__main__":
    generate_json_file()
    with Path.open(FILE_PATH, "r") as file:
        data = json.load(file)

    unique_square_of_prime = {number["value"] ** 2 for number in data if is_prime(number["value"])}
    print(unique_square_of_prime)
