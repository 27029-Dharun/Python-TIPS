"""Demonstrates the get method usage."""

import requests
import truststore

SUCCESS_CODE = 200

truststore.inject_into_ssl()


def get_posts_error_handling(url: str) -> None:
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

        except requests.exceptions.Timeout:
            print("Request timed out. Please try again.")

        except requests.exceptions.TooManyRedirects:
            print("Too many redirects occurred.")

        except requests.exceptions.SSLError:
            print("SSL certificate verification failed.")

        except requests.exceptions.ConnectionError:
            print("Connection failed. Check your internet connection.")

        except requests.exceptions.HTTPError as error:
            print(f"HTTP error occurred: {error}")

        except requests.exceptions.RequestException as error:
            print(f"An unexpected request error occurred: {error}")


if __name__ == "__main__":
    get_posts_error_handling("https://jsonplaceholder.typicode.com/posts")
    get_posts_error_handling("https://jsonplaceholder.typicode.com/invalid")
