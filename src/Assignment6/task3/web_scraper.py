"""Scraps the web page."""

import requests
from bs4 import BeautifulSoup, FeatureNotFound


def scrap_data(url: str) -> str:
    """Scraps the webpage and return the text.

    Args:
        url (str): The url to be scraped.

    Returns:
        str: The string to return from the page.
    """
    data = requests.get(url, verify=False, timeout=10)  # noqa: S501

    soup = BeautifulSoup(data.text, "html.parser")
    content = soup.find("div", attrs={"class": "mw-aria-live-region"})

    if content is None:
        return "Content not found!"

    return content.get_text(separator=" ", strip=True)


if __name__ == "__main__":
    try:
        print(scrap_data(r"https://en.wikipedia.org/wiki/Python"))

    except FeatureNotFound:
        print("HTML parser is not available")

    except (TypeError, ValueError) as error:
        print(f"HTML parsing failed: {error}")
