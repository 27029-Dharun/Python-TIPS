"""."""


try:
    import requests as rq
    from bs4 import BeautifulSoup
    if __name__ == "__main__":
        res = rq.get("https://en.wikipedia.org/wiki/F1")  # noqa: S113
        soup = BeautifulSoup(res.text, "html.parser")
        data = soup.find("h1")
        print(data.text)  # noqa: T201

except ModuleNotFoundError:
    print("Module is not found!! Try again!!!")  # noqa: T201
