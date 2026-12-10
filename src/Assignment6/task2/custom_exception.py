"""Demonstrates the custom exception."""

AGE_LIMIT = 13


class InvalidAgeExceptionError(Exception):
    """Invalid age exception.

    Args:
        Exception (_type_): Raised when the age is invalid.
    """

    def __init__(self, message: str) -> None:
        """Initialize the instance of the exception.

        Args:
            message (str): The error message.
        """
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        """Returns the message.

        Returns:
            str: The error message.
        """
        return f"{self.message}"


def validate_user_age(age: int) -> bool:
    """Checks validity of age.

    This function checks if the age entered is a valid one.

    Args: age(int): holds the age as input
    Returns: bool
    """
    if age <= 0:
        msg = "Entered age is invalid and less than zero! Try again!"
        raise InvalidAgeExceptionError(msg)

    return age >= AGE_LIMIT


if __name__ == "__main__":
    try:
        print("Valid age : ", validate_user_age(10))
        print("Valid age : ", validate_user_age(-10))
        print("Valid age : ", validate_user_age(23))  # Never executes.
    except InvalidAgeExceptionError as err:
        print(err)
