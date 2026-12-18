"""Demonstrates the difference between the threading and multithreading."""

import csv
import math
import threading
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import requests
import truststore

truststore.inject_into_ssl()


def extract_id(url: str) -> int:
    """Fetch the url and returns the id.

    Args:
        url (str): The url to fetch.

    Returns:
        int: The integer number to fetch.
    """
    response = requests.get(url=url, timeout=10)
    data = response.json()
    return int(data["id"])


def calculate_factorial(number: int) -> int:
    """Calculates the factorial of the number.

    Args:
        number (int): The id to find the factorial.

    Returns:
        int: The factorial of the number.
    """
    return math.factorial(number)


def process_url(url: str) -> None:
    """Run the thread.

    Args:
        url (str): The url to extract from.
    """
    factorial = calculate_factorial(extract_id(url))
    return [url, id, factorial]


def write_csv(filename: str, results: list) -> None:
    """Writes the result in the csv.

    Args:
        filename (str): The name of the file.
        results (list): The result of all the calls.
    """
    with Path.open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["URL", "ID", "Factorial"])
        writer.writerows(results)


def run_threading(urls: list) -> float:
    """Runs with many threads.

    Args:
        urls (list): The url list.

    Returns:
        float: The time taken to run with multiple threads.
    """
    start = time.perf_counter()
    results = []
    threads = []

    for url in urls:
        thread = threading.Thread(
            target=process_url,
            args=(url,),
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    write_csv("threading_results.csv", results)

    return time.perf_counter() - start


def run_multiprocessing(urls: list) -> float:
    """Run the process with multiple process.

    Args:
        urls (list): The list of urls.

    Returns:
        _type_: The time taken to run with process.
    """
    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(process_url, urls))

    write_csv("multiprocessing_results.csv", results)

    end = time.perf_counter()

    return end - start


if __name__ == "__main__":
    urls = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 101)]

    threading_time = run_threading(urls)
    multiprocessing_time = run_multiprocessing(urls)

    print(f"Threading: {threading_time:.2f} seconds")
    print(f"Multiprocessing: {multiprocessing_time:.2f} seconds")
