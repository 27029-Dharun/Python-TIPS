"""Analyze the json file."""

import json
from pathlib import Path
from typing import Any


def json_analyzer(file_name: str) -> dict:
    """Reads and anlyze the json content from a json file.

    Args:
        file_name (str): The json file path to read.

    Returns:
        dict: The flatten json content.
    """
    with Path(file_name).open("r") as f:
        data = json.load(f)

    nested_json = flatten(data)
    depth_json = count_depth(data)

    return {
        "nested_json": nested_json,
        "depth_count": depth_json,
    }


def flatten(obj: object, parent_key: str = "", sep: str = ".") -> json:
    """Flattens the json content.

    Args:
        obj (Any): The json object to flatten.
        parent_key (str, optional): The parent key. Defaults to "".
        sep (str, optional): The seperator to join the nested key. Defaults to ".".

    Returns:
        json: The flattened json file.
    """
    items: dict[str, Any] = {}

    if isinstance(obj, dict):
        for key, value in obj.items():
            new_key = f"{parent_key}{sep}{key}" if parent_key else key
            items.update(flatten(value, new_key, sep))

    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            new_key = f"{parent_key}{sep}{index}" if parent_key else str(index)
            items.update(flatten(value, new_key, sep))

    else:
        items[parent_key] = obj

    return items


def count_depth(obj: object, depth: int = 0, depth_count: dict | None = None) -> dict:
    """Count the depth of the json.

    Args:
        obj (object): The json object
        depth (int, optional): The depth of the json. Defaults to 0.
        depth_count (dict[int, int] | None, optional): depth count dictionary. Defaults to None.

    Returns:
        dict[int, int]: The dictionary with the of the count.
    """
    if depth_count is None:
        depth_count = {}

    if isinstance(obj, dict):
        depth_count[depth] = depth_count.get(depth, 0) + len(obj)

        for value in obj.values():
            count_depth(value, depth + 1, depth_count)

    elif isinstance(obj, list):
        for item in obj:
            count_depth(item, depth, depth_count)

    return depth_count


if __name__ == "__main__":
    result = json_analyzer("data.json")

    print("\nFlattened JSON:")
    print(result["nested_json"])

    print("\nDepth Count:")
    print(result["depth_count"])
