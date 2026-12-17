"""Introspect object."""


def introspect(obj: object) -> None:
    """Introspect the object and print the details."""
    print("Type:", type(obj))
    print("Doc string: ", obj.__doc__)
    if isinstance(obj, Animal):
        print("Instance of Animal.")

    print("List of all the attribute and methods:")
    for name in vars(obj):
        print(name)

    print("Attributes and methods", name)
    print("Present in the module: ", type(obj).__module__)


class Animal:
    """Represnts an animal blueprint."""

    def __init__(self) -> None:
        """Initilalize the object."""
        self.name = "Dog"
        self.age = 20

    def walk() -> None:
        """Walk method."""
        print("Walking")


def calculate_sum(*args: int) -> int:
    """Claculates the sum of the all the numbers.

    Returns:
        int: The sum of all the numbers.
    """
    result = 0

    for i in args:
        result += i

    return result


if __name__ == "__main__":
    print("Built in objects: ")
    introspect(10)
    introspect([1, 2, 3])
    introspect({"name": "Dharun"})

    print("Class")
    introspect(Animal)

    print("Class instance")
    introspect(Animal())

    print("User-defined function")
    introspect(calculate_sum)

    print("Built-in function: ")
    introspect(len)

    print("Built in class:")
    introspect(int)
