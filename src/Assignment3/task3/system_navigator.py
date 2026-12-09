"""COntains the system navigator logic."""

import os
import sys
from pathlib import Path


def system_navigator(path: Path) -> dict:
    """Navigates to all the directories and collect the information.

    Args:
        path (Path): The path of the directory.

    Returns:
        dict: The dictionary containing the file count information and the system information.
    """
    if not Path.exists(path):
        msg = "Path doesn't exists."
        raise FileNotFoundError(msg)

    if not Path.is_dir(path):
        msg = "The path is not a directory."
        raise NotADirectoryError(msg)

    files_counts = {}

    for root, _, files in os.walk(path):
        files_counts[root] = len(files)

    sys_info = {
        "python_version": sys.version,
        "platform": sys.platform,
        "operating_system": os.name,
    }

    return {
        "files_counts": files_counts,
        "system_info": sys_info,
    }


if __name__ == "__main__":
    path = Path(r"C:\Python")
    print(system_navigator(path))
