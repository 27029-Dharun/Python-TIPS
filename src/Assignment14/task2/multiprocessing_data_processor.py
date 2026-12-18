"""Multiprocessing data in with process."""

import heapq
import math
import multiprocessing
import time

import numpy as np


def sort(array: list) -> None:
    """Sorts the data."""
    return sorted(array)


def main(process_count: int, data: list) -> float:
    """Creates process and performs sort.

    Args:
        process_count (int): The number of process to create.
        data (list): The list to sort.

    Returns:
        float: The elapsed time taken.
    """
    start_time = time.perf_counter()

    chunk_size = math.ceil(len(data) // process_count)

    chunks = [data[i : i + chunk_size] for i in range(0, len(data), chunk_size)]

    with multiprocessing.Pool(processes=process_count) as pool:
        sorted_chunks = pool.map(sort, chunks)

    # Aggregates sort
    list(heapq.merge(*sorted_chunks))

    return time.perf_counter() - start_time


if __name__ == "__main__":
    data = np.random.default_rng(seed=42).integers(
        low=0,
        high=100_000_000,
        size=100_000_000,
        dtype=np.int64,
    )

    for i in range(1, 3):
        print(f"Workers {i} - Time taken: {main(i, data)}")

    start_time = time.perf_counter()
    sorted(data)

    print("Time taken to sort without pool", time.perf_counter() - start_time)
