"""Demonstrates the get method usage."""

import requests
import truststore

SUCCESS_CODE = 200

truststore.inject_into_ssl()


def get_posts_with_parameters(url: str) -> None:
    """Fetch posts from the REST API."""
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    params = {"userId": 1}

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        print(data)

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")


if __name__ == "__main__":
    get_posts_with_parameters("https://jsonplaceholder.typicode.com/posts")
