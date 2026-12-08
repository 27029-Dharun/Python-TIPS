"""Simple JSON Database Manager."""

import json
from pathlib import Path
from typing import Any

DATABASE_FILE = "database.json"


def database_manager(
    command: str,
    data: dict[str, Any] | None = None,
    record_id: int | None = None,
) -> None:
    """Perform CRUD operations on a JSON database.

    Args:
        command (str): CREATE, READ, UPDATE, DELETE
        data (dict | None): Record data
        record_id (int | None): Record id
    """
    command = command.upper()

    if not Path.exists(DATABASE_FILE):
        with Path.open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    with Path.open(DATABASE_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    if command == "CREATE":
        create(data, records)

    elif command == "READ":
        read(record_id, records)

    elif command == "UPDATE":
        update(data, record_id, records)

    elif command == "DELETE":
        delete(record_id, records)

    else:
        print("Invalid command")


def delete(record_id: int, records: object) -> None:
    """Deletes a record from the json file.

    Args:
        record_id (int): The record int to delete.
        records (object): _description_
    """
    original_count = len(records)

    records = [record for record in records if record.get("id") != record_id]

    if len(records) < original_count:
        with Path.open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

        print("DELETE successful")
    else:
        print("Record not found")


def update(data: object, record_id: int, records: object) -> None:
    """Updates a record in the database.

    Args:
        data (object): The description of the data.
        record_id (int): The record id to read the update.
        records (object): The records from the file.
    """
    updated = False

    for record in records:
        if record.get("id") == record_id:
            record.update(data)
            updated = True
            break

    if updated:
        with Path.open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

        print("UPDATE successful")
    else:
        print("Record not found")


def read(record_id: int | None, records: object) -> None:
    """Reads the entries from the database.

    Args:
        record_id (int | None): The record id to read.
        records (object): The records from the file.
    """
    if record_id is None:
        print("All Records:")
        for record in records:
            print(record)
    else:
        for record in records:
            if record.get("id") == record_id:
                print("Record Found:")
                print(record)
                return

        print("Record not found")


def create(data: object, records: object) -> None:
    """Creates a object and adds it to the record.

    Args:
        data (object): The data object to add.
        records (object): The records existing in the file.
    """
    records.append(data)

    with Path.open(DATABASE_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    print("CREATED successful")


if __name__ == "__main__":
    database_manager(
        "CREATE",
        {
            "id": 1,
            "name": "Dharun",
            "role": "Developer",
        },
    )

    database_manager(
        "CREATE",
        {
            "id": 2,
            "name": "Arun",
            "role": "Tester",
        },
    )

    database_manager("READ")

    database_manager(
        "UPDATE",
        {
            "role": "Senior Developer",
        },
        record_id=1,
    )

    database_manager("READ", record_id=1)

    database_manager("DELETE", record_id=2)

    database_manager("READ")
