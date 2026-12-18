"""Demonstrates multi threading."""

import json
import queue
import threading
import time
from pathlib import Path
from typing import Any

import requests
import truststore
from bs4 import BeautifulSoup

truststore.inject_into_ssl()
OUTPUT_PATH = "result.json"
URLS = [
    "https://www.geeksforgeeks.org/operating-systems/multithreading-in-operating-system/",
    "https://www.geeksforgeeks.org/operating-systems/cpu-scheduling-in-operating-systems/",
    "https://www.geeksforgeeks.org/operating-systems/introduction-of-process-synchronization/",
    "https://www.geeksforgeeks.org/operating-systems/solutions-to-critical-section-problem/",
    "https://www.geeksforgeeks.org/operating-systems/introduction-of-deadlock-in-operating-system/",
    "https://www.geeksforgeeks.org/operating-systems/classical-ipc-problems/",
    "https://www.geeksforgeeks.org/operating-systems/handling-deadlocks/",
    "https://www.geeksforgeeks.org/operating-systems/multithreading-in-operating-system/",
    "https://quotes.toscrape.com/",
    "https://quotes.toscrape.com/page/2/",
    "https://quotes.toscrape.com/page/3/",
    "https://quotes.toscrape.com/page/4/",
    "https://quotes.toscrape.com/page/5/",
    "https://books.toscrape.com/",
    "https://books.toscrape.com/catalogue/page-2.html",
    "https://books.toscrape.com/catalogue/page-3.html",
    "https://books.toscrape.com/catalogue/page-4.html",
    "https://books.toscrape.com/catalogue/page-5.html",
]

url_queue: queue.Queue = queue.Queue()
lock = threading.Lock()

processing_urls: set[str] = set()

results: list[dict[str, Any]] = []


def scrape(url: str) -> dict[str, Any]:
    """Fetch a webpage and extract useful HTML information."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else ""

        headings = [heading.get_text(strip=True) for heading in soup.find_all(["h1", "h2"])]

    except requests.RequestException as error:
        return {
            "url": url,
            "status": "failed",
            "error": str(error),
        }
    else:
        return {
            "url": url,
            "title": title,
            "headings": headings,
            "status": "success",
        }


def worker() -> None:
    """Dequeue from the queue and calls the scrape method."""
    while True:
        try:
            url = url_queue.get_nowait()
        except queue.Empty:
            break

        try:
            with lock:
                if url in processing_urls:
                    continue

                processing_urls.add(url)

            data = scrape(url)

            with lock:
                results.append(data)

        finally:
            url_queue.task_done()


def save_result(data: object) -> None:
    """Saves results to the json file."""
    with Path.open(OUTPUT_PATH, "w") as file:
        json.dump(data, file, indent=4)


def main(worker_count: int) -> float:
    """Initliazes the worker and stores the data in the json file.

    Args:
        worker_count (int): The number of worker.

    Returns:
        float: The time taken to scrape.
    """
    results.clear()
    processing_urls.clear()

    for url in URLS:
        url_queue.put(url)

    threads = []

    start_time = time.perf_counter()

    for index in range(worker_count):
        thread = threading.Thread(
            target=worker,
            name=f"Worker-{index + 1}",
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    save_result(results)

    return time.perf_counter() - start_time


if __name__ == "__main__":
    for i in range(3, 7):
        print(f"Workers {i} - Time taken: {main(i)}")
