"""."""

import mmap
from pathlib import Path

from src.Assignment8.task1.advanced_file_operation import AdvancedFileOps

ONE_KB = 1024 * 1024


class LogAggregator(AdvancedFileOps):
    """Aggregates multiple log files into a single file."""

    def __init__(self, directory: str) -> None:
        """Initialize the log directory."""
        self.directory = Path(directory)
        super().__init__("file.txt")

    def aggregate_logs(self, output_file: str) -> None:
        """Aggregates the logs from all the log file.

        Args:
            output_file (str): The ouput directory of the aggregated log file.

        Raises:
            FileNotFoundError: The exception raised with the file is not found.
        """
        if not self.directory.is_dir():
            msg = "Log directory not found."
            raise FileNotFoundError(msg)

        log_files = sorted(self.directory.glob("*.log"))

        output_path = Path(output_file).resolve()

        log_files = [log_file for log_file in log_files if log_file.resolve() != output_path]

        if not log_files:
            msg = "No log files found."
            raise FileNotFoundError(msg)

        with output_path.open("wb") as destination:
            for log_file in log_files:
                self.file_path = str(log_file)

                buffer_size = self.optimize_buffer()
                file_size = log_file.stat().st_size

                if file_size > ONE_KB * ONE_KB:
                    with (
                        log_file.open("rb") as source,
                        mmap.mmap(
                            source.fileno(),
                            0,
                            access=mmap.ACCESS_READ,
                        ) as mapped_file,
                    ):
                        for position in range(0, file_size, buffer_size):
                            destination.write(
                                mapped_file[position : position + buffer_size],
                            )

                else:
                    with log_file.open(
                        "rb",
                        buffering=buffer_size,
                    ) as source:
                        while chunk := source.read(buffer_size):
                            destination.write(chunk)

                if file_size > 0:
                    with log_file.open("rb") as source:
                        source.seek(-1, 2)

                        if source.read(1) != b"\n":
                            destination.write(b"\n")

        print("Logs aggregated successfully.")


if __name__ == "__main__":
    log_aggregator = LogAggregator("logs")
    log_aggregator.aggregate_logs("logs.txt")
