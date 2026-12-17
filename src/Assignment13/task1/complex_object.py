"""Demonstrates the introspection concept."""

import inspect


class ComplexObject:
    """Complex object with attributes and methods."""

    def __init__(self, name: str) -> None:
        """Initialize the object.

        Args:
            name (str): The name of the object.
        """
        self.name = name
        self._value = 12

    @property
    def value(self) -> int:
        """Returns the value.

        Returns:
            int: The value.
        """
        return self._value

    def public_method(self) -> None:
        """Public method."""
        print("Public method.")

    def _private_helper(self) -> None:
        """Private helper."""
        print("Private helper method.")

    def __mangled_private(self) -> None:
        """Private method."""
        print("Private method.")

    @classmethod
    def create_default(cls) -> object:
        """Returns a object."""
        return cls("Default")

    @staticmethod
    def utility_helper() -> None:
        """Utility helper."""
        print("Static method")


def inspect_object(obj: ComplexObject) -> None:
    """Inspects the class object.

    Args:
        obj (ComplexObject): The class to inspect.
    """
    cls = type(obj)

    print("Class:", cls.__name__)

    print("\nInstance Attributes:")
    for name, value in vars(obj).items():
        print(f"{name}: {value}")

    public_methods = []
    private_methods = []
    static_methods = []
    class_methods = []
    properties = []

    for name, value in vars(cls).items():
        if name.startswith("__") and name.endswith("__"):
            continue

        if isinstance(value, staticmethod):
            static_methods.append(name)

        elif isinstance(value, classmethod):
            class_methods.append(name)

        elif isinstance(value, property):
            properties.append(name)

        elif inspect.isfunction(value):
            if name.startswith("_"):
                private_methods.append(name)

            elif not name.startswith("__"):
                public_methods.append(name)

    print("\nPublic Instance Methods:", public_methods)
    print("Private Instance Methods:", private_methods)
    print("Static Methods:", static_methods)
    print("Class Methods:", class_methods)
    print("Properties:", properties)


if __name__ == "__main__":
    complex_obj = ComplexObject("Name")

    print(complex_obj.name)

    inspect_object(complex_obj)
