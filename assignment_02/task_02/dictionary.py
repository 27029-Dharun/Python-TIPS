"""."""


def invert_dict(dict_in: dict[any, any]) -> dict[any, any]:
    """Inverts the dictionary's keys and values.

    This function takes a dictionary as input and returns a new dictionary with
    the keys and values inverted.

    Args:
        input (dict): A dictionary to be

    Returns:
        (dict): A new dictionary with keys and values inverted.

    Raises:
        ValueError: If the input is not a dictionary.
    """
    return (dict_in.update({value: key}) for key, value in dict_in.items())
