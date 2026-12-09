"""Simple JSON Database Manager."""

import json
from pathlib import Path
from typing import Any

DATABASE_FILE = Path("database.json")

Record = dict[str, Any]


def load_records() -> list[Record]:
    """Load records from the JSON database."""
    if not DATABASE_FILE.exists():
        DATABASE_FILE.write_text("[]", encoding="utf-8")

    with DATABASE_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_records(records: list[Record]) -> None:
    """Save records to the JSON database."""
    with DATABASE_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)


def database_manager(
    command: str,
    data: Record | None = None,
    record_id: int | None = None,
) -> None:
    """Perform CRUD operations on the JSON database.

    Args:
        command (str): CREATE, READ, UPDATE, DELETE
        data (Record | None): Record data.
        record_id (int | None): Record ID.
    """
    records = load_records()
    command = command.upper()

    if command == "CREATE":
        if data is None:
            print("Data is required for CREATE")
            return

        create(data, records)

    elif command == "READ":
        read(record_id, records)

    elif command == "UPDATE":
        if data is None or record_id is None:
            print("Data and record_id are required for UPDATE")
            return

        update(data, record_id, records)

    elif command == "DELETE":
        if record_id is None:
            print("record_id is required for DELETE")
            return

        delete(record_id, records)

    else:
        print("Invalid command")


def create(data: Record, records: list[Record]) -> None:
    """Create a new record.

    Args:
        data (Record): Record to add.
        records (list[Record]): Existing records.
    """
    if any(record["id"] == data["id"] for record in records):
        print("Record ID already exists")
        return

    records.append(data)
    save_records(records)

    print("CREATE successful")


def read(
    record_id: int | None,
    records: list[Record],
) -> None:
    """Read records from the database.

    Args:
        record_id (int | None): Record ID to search.
        records (list[Record]): Existing records.
    """
    if record_id is None:
        print("All Records:")

        for record in records:
            print(json.dumps(record, indent=4))

        return

    for record in records:
        if record["id"] == record_id:
            print("Record Found:")
            print(json.dumps(record, indent=4))
            return

    print("Record not found")


def update(
    data: Record,
    record_id: int,
    records: list[Record],
) -> None:
    """Update an existing record.

    Args:
        data (Record): Data to update.
        record_id (int): Record ID to update.
        records (list[Record]): Existing records.
    """
    for record in records:
        if record["id"] == record_id:
            record.update(data)

            save_records(records)
            print("UPDATE successful")
            return

    print("Record not found")


def delete(
    record_id: int,
    records: list[Record],
) -> None:
    """Delete a record.

    Args:
        record_id (int): Record ID to delete.
        records (list[Record]): Existing records.
    """
    updated_records = [record for record in records if record["id"] != record_id]

    if len(updated_records) == len(records):
        print("Record not found")
        return

    save_records(updated_records)
    print("DELETE successful")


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

    database_manager(
        "READ",
        record_id=1,
    )

    database_manager(
        "DELETE",
        record_id=2,
    )

    database_manager("READ")
