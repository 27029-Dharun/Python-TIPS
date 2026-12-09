"""Illustrate the immutability in python."""


def demonstrate_immutability() -> None:
    """Demonstrate immutability in python."""
    string = "Python"
    integer_value = 20

    try:
        string[0] = "M"
    except TypeError:
        print("String is immutable.")

    try:
        integer_value[0] = 1
    except TypeError:
        print("Integer is immutable.")

    print(string)
    print(integer_value)

    # Changing the value of the integer/other immutable datatype will create a new object.

    print(id(integer_value))
    integer_value = 10
    print(id(integer_value))

    print("Different identify of the object indicates that the different objects is created.")


if __name__ == "__main__":
    demonstrate_immutability()
