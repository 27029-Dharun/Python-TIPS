"""."""


class InvalidAgeExceptionError(Exception):
    """Custom exception to replace default exceptions.

    This is a custom exception toreplace ValueError which is raised when the
    invalid age is entered
    """
    pass  # noqa: PIE790


def validate_user_age(age: int) -> bool:
    """Checks validity of age.

    This function checks if the age entered is a valid one.

    Args: age(int): holds the age as input
    Returns: bool
    """
    if (age <= 0):
        msg = "Entered age is invalid and less than zero! Try again!"
        raise InvalidAgeExceptionError(msg)
    return age >= 13  # noqa: PLR2004


if __name__ == "__main__":
    try:
        age = int(input("Enter age: "))
        validate_user_age(age)
    except InvalidAgeExceptionError as e:
        print(f"Age: {age}, Exception: {e}")  # noqa: T201
