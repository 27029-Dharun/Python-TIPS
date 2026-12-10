"""Demonstrates web scraping."""

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def scrap_data(url: str) -> dict[str, str]:
    """Scraps the webpage and return the text.

    Args:
        url (str): The url to be scraped.

    Returns:
        str: The string to return from the page.
    """
    data = requests.get(url, verify=False, timeout=10)  # noqa: S501
    soup = BeautifulSoup(data.text, "html.parser")

    a_tags = list(soup.find_all("a"))

    wiki_links = [a for a in a_tags if a.has_attr("href")]

    return {a.get_text(strip=True): a["href"] for a in wiki_links if a.get_text(strip=True)}


if __name__ == "__main__":
    print(
        scrap_data(
            r"https://www.geeksforgeeks.org/python/python-program-to-check-whether-a-number-is-prime-or-not/",
        ),
    )
