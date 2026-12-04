"""."""
import json
from datetime import datetime
from pathlib import Path


def fetch_datetime() -> str:
    """Returns timestamp.

    This function returns the current date and time as string to log the
    operations performed
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # noqa: DTZ005


def handle_mode_error() -> None:
    """Called when the user chooses a different option other than Y/N.

    This function is called when the user enters a different alphabet other
    than Yes or No
    """
    print("Enter a valid mode to execute")  # noqa: T201


def assign_op(operation: str, path: str) -> None:
    """Gets the operaiton to be performed as a string and assigns function.

    This function gets the operation to be performed on the file as a string
    and assigns the operation

    Args:
        operation (str): Operation to be performed.
        path (str): Path to open file in appropriate modes to operate
    """
    operation = operation.lower()
    if operation == "create":
        create_entry(path)
    elif operation == "read":
        read_entry(path)
    elif operation == "update":
        update_entry(path)
    elif operation == "delete":
        delete_entry(path)
    else:
        print("Enter a valid operation")  # noqa: T201


def create_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    name = input("Enter Employee_Name: ")
    id_no = input("Enter Employee_ID: ")
    stack = input("Enter tech stack: ")
    data = {
        "name": name,
        "id": id_no,
        "stack": stack,
        }
    with Path.open(path, "a+") as file:
        file.write(json.dumps(data) + "\n")
    print(fetch_datetime(), " Creation successful")  # noqa: T201


def read_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    with Path.open(path, "r") as file:
        lines = file.readlines()
    mode = input("Do you need to read all the data? (y/n): ")
    if mode == "y":
        for i in lines:
            data = json.loads(i)
            print(data)  # noqa: T201
    elif mode == "n":
        flag = 0
        id_no = int(input("Enter the Employee ID: "))
        for i in range(len(lines)):
            data = json.loads(lines[i])
            if (data["id"] == str(id_no)):
                print(data)  # noqa: T201
                break
        if (flag == 0):
            print(fetch_datetime(), " Reading successful")  # noqa: T201
        else:
            print("Invalid Employee ID")  # noqa: T201
            print(fetch_datetime(), " Reading unsuccessful")  # noqa: T201

    else:
        handle_mode_error()


def update_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    with Path.open(path, "r") as file:
        lines = file.readlines()
    id_no = input("Enter the id to update: ")
    flag = 0
    for i in range(len(lines)):
        data = json.loads(lines[i])
        if data["id"] == id_no:
            print("Enter all the values to be updated:")  # noqa: T201
            name = input("Enter new name: ")
            stack = input("Enter the new tech stack: ")
            data.update({
                "name": name,
                "stack": stack,
            })
            lines[i] = json.dumps(data) + "\n"
            break
        else:  # noqa: RET508
            print("ID number not found!!!")  # noqa: T201
            flag = 1
            break
    with Path.open(path, "w") as file:
        file.writelines(lines)
    if (flag == 0):
        print(fetch_datetime(), " Updation successful")  # noqa: T201
    else:
        print(fetch_datetime(), " Updation unsuccessful")  # noqa: T201


def delete_entry(path: str) -> None:
    """Creates a new entry.

    A new entry is created by getting data from the user.

    Args:
        path (str): Path to open file in appropriate modes to operate
    """
    mode = input("Do you need to delete all data? (y/n): ")
    with Path.open(path, "r") as file:
        lines = file.readlines()
    flag = 0
    if mode == "y":
        lines = []
    elif mode == "n":
        id_no = int(input("Enter the Employee ID to delete: "))
        for i in range(len(lines)):
            data = json.loads(lines[i])
            if (data["id"] == str(id_no)):
                lines.pop(i)
                break
    else:
        handle_mode_error()
    with Path.open(path, "w") as file:
        file.writelines(lines)
    if (flag == 0):
        print(fetch_datetime(), " Deletion successful")  # noqa: T201
    else:
        print(fetch_datetime(), " Deletion unsuccessful")  # noqa: T201


def database_management(path: str) -> None:
    """Gets the path from the user and provides CRUD Operations.

    This function gets the path of the file and allows the user to perform
    CRUD operations on the file.

    Args:
        path (str): Obtains the path to create a file and perform CRUD
    """
    assign_op(input(
        "Choose one from CRUD:\n1.CREATE\n2.READ\n3.UPDATE\n4.DELETE\n"), path)


if __name__ == "__main__":
    database_management(input("Enter a valid filepath: "))
