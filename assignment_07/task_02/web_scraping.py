"""."""

import requests
from bs4 import BeautifulSoup

if __name__ == "__main__":
    url = "http://quotes.toscrape.com"
    page = requests.get(url)  # noqa: S113
    soup = BeautifulSoup(page.content, "html.parser")
    data = soup.find_all("a")
    for i in data:
        print(i.text)  # noqa: T201
