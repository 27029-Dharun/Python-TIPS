"""Demonstrates the get method usage."""

import requests
import truststore

SUCCESS_CODE = 200

truststore.inject_into_ssl()


def get_post(url: str) -> None:
    """Fetch posts from the REST API."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        print(data)

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")


if __name__ == "__main__":
    get_post("https://jsonplaceholder.typicode.com/posts")
