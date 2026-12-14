"""Provide advanced file operations using buffering and memory mapping."""

import mmap
from collections.abc import Iterator
from pathlib import Path

ONE_KB = 1024
ONE_MB = ONE_KB * ONE_KB
LARGE_FILE_THRESHOLD = ONE_MB


class AdvancedFileOps:
    """Perform buffered and memory-mapped file operations."""

    def __init__(self, file_path: str | Path) -> None:
        """Initialize the file path.

        Args:
            file_path: Path of the file to process.
        """
        self.file_path = Path(file_path)

    def optimize_buffer(self) -> int:
        """Determine the buffer size based on file size.

        Returns:
            Recommended buffer size in bytes.
        """
        try:
            file_size = self.file_path.stat().st_size
        except FileNotFoundError:
            file_size = 0

        if file_size < ONE_KB:
            return ONE_KB

        if file_size < ONE_MB:
            return 4096

        if file_size < 10 * ONE_MB:
            return 8192

        return 16384

    def read_file(self) -> Iterator[str]:
        """Read a file line by line using buffering.

        Yields:
            Individual lines from the file.
        """
        try:
            buffer_size = self.optimize_buffer()

            with self.file_path.open(
                mode="r",
                encoding="utf-8",
                buffering=buffer_size,
            ) as file:
                yield from file

        except FileNotFoundError:
            print(f"File not found: {self.file_path}")

        except PermissionError:
            print(f"Permission denied: {self.file_path}")

        except UnicodeError as error:
            print(f"Encoding error: {error}")

        except OSError as error:
            print(f"OS error: {error}")

    def write_file(self, data: str) -> None:
        """Append data to a file using buffering.

        Args:
            data: Text to append to the file.
        """
        try:
            buffer_size = self.optimize_buffer()

            with self.file_path.open(
                mode="a",
                encoding="utf-8",
                buffering=buffer_size,
            ) as file:
                file.write(data.rstrip("\n") + "\n")

        except PermissionError:
            print(f"Permission denied: {self.file_path}")

        except OSError as error:
            print(f"OS error: {error}")

    def handle_large_read(self) -> Iterator[bytes]:
        """Read a large file using memory mapping.

        Yields:
            Chunks of bytes from the mapped file.
        """
        try:
            file_size = self.file_path.stat().st_size

            if file_size <= LARGE_FILE_THRESHOLD:
                return

            chunk_size = self.optimize_buffer()

            with (
                self.file_path.open("rb") as file,
                mmap.mmap(
                    file.fileno(),
                    0,
                    access=mmap.ACCESS_READ,
                ) as mapped_file,
            ):
                for position in range(0, file_size, chunk_size):
                    yield mapped_file[position : position + chunk_size]

        except FileNotFoundError:
            print(f"File not found: {self.file_path}")

        except PermissionError:
            print(f"Permission denied: {self.file_path}")

        except OSError as error:
            print(f"OS error: {error}")

    def handle_large_file_write(
        self,
        data: bytes,
        offset: int = 0,
    ) -> None:
        """Overwrite bytes in a large file using memory mapping.

        Args:
            data: Bytes to write.
            offset: Starting byte position.

        Raises:
            ValueError: If the write is outside the file boundaries.
        """
        if offset < 0:
            msg = "Offset cannot be negative."
            raise ValueError(msg)

        try:
            file_size = self.file_path.stat().st_size

            if file_size <= LARGE_FILE_THRESHOLD:
                msg = "File size must be greater than 1 MB."
                raise ValueError(msg)

            if offset + len(data) > file_size:
                msg = "Data exceeds the existing file size."
                raise ValueError(msg)

            if not data:
                return

            with (
                self.file_path.open("r+b") as file,
                mmap.mmap(
                    file.fileno(),
                    0,
                    access=mmap.ACCESS_WRITE,
                ) as mapped_file,
            ):
                mapped_file[offset : offset + len(data)] = data
                mapped_file.flush()

        except FileNotFoundError:
            print(f"File not found: {self.file_path}")

        except PermissionError:
            print(f"Permission denied: {self.file_path}")

        except OSError as error:
            print(f"OS error: {error}")


if __name__ == "__main__":
    employee_file = AdvancedFileOps("employee.txt")

    employee_file.write_file("Dharun")
    employee_file.write_file("Arun")

    for line in employee_file.read_file():
        print(line, end="")
