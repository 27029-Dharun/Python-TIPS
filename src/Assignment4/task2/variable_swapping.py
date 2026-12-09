"""Swapping of varibles."""


def swapping_with_temp_variables() -> None:
    """Swapping of two numbers with third variable."""
    first_number = 10
    second_number = 30

    print("value of variable before swapping: ", first_number, second_number)

    temp = first_number
    first_number = second_number
    second_number = temp

    print("value of variable after swapping: ", first_number, second_number)


def swapping_without_temp_variables() -> None:
    """Swapping of two numbers without third variable."""
    first_number = 10
    second_number = 10

    print("value of variable before swapping: ", first_number, second_number)

    first_number, second_number = second_number, first_number

    print("value of variable after swapping: ", first_number, second_number)


if __name__ == "__main__":
    swapping_with_temp_variables()
    swapping_without_temp_variables()
