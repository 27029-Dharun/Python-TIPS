"""."""

import os
import sys


def system_navigator(path: str) -> None:
    """Takes the path as input and counts the number of files.

    This function gets the path as input, navigates through all the possible
    destinations and returns the count of files present within that.

    Args:
        path (str): Path to be iterated.
    """
    file_count = {}
    for root, _dirs, files in os.walk(path):
        file_count[root] = len(files)
    sys_info = {"Version": sys.version,
                "Platform": sys.platform}
    return {"File_count": file_count, "System_info": sys_info}


if __name__ == "__main__":
    system_navigator(input("Enter the path to navigate: "))
