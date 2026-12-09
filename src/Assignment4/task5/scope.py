"""Demonstrates of scope of variables."""

global_variable = 10


def understanding_scope() -> None:
    """Demonstrates scope."""
    local_variable_declared_global = 5

    print("Accessing global variable inside the function", global_variable)
    print("Accessing local variable inside the function", local_variable_declared_global)


if __name__ == "__main__":
    understanding_scope()

    print("Accessing global variable outside the function", global_variable)

    # local_variable_declared_global - not accessable here.
    # Can use the global keyword to make the local variable accessible globally.
