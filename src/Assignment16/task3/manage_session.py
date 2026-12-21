"""Demonstrates the get method usage."""

import requests
import truststore

SUCCESS_CODE = 200

truststore.inject_into_ssl()


def manage_session(url: str) -> None:
    """Fetch posts from the REST API."""
    with requests.Session() as session:
        try:
            session.headers.update(
                {
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
            )
            params = {"userId": 1}
            response = session.get(url, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            print(data)

        except requests.exceptions.RequestException as error:
            print(f"Request failed: {error}")


if __name__ == "__main__":
    manage_session("https://jsonplaceholder.typicode.com/posts")
