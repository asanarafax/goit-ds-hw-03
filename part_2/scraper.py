import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "http://quotes.toscrape.com"

quotes = []
authors = {}

page = 1
while True:
    url = f"{BASE_URL}/page/{page}/"
    response = requests.get(url)
    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    quote_elements = soup.select(".quote")

    if not quote_elements:
        break

    for q in quote_elements:
        text = q.select_one(".text").get_text()
        author = q.select_one(".author").get_text()
        tags = [tag.get_text() for tag in q.select(".tags .tag")]

        quotes.append({
            "quote": text,
            "author": author,
            "tags": tags
        })

        # посилання на сторінку автора
        author_link = q.select_one("a")["href"]
        author_url = BASE_URL + author_link
        if author not in authors:
            author_page = requests.get(author_url)
            author_soup = BeautifulSoup(author_page.text, "html.parser")
            fullname = author_soup.select_one(".author-title").get_text()
            born_date = author_soup.select_one(".author-born-date").get_text()
            born_location = author_soup.select_one(".author-born-location").get_text()
            description = author_soup.select_one(".author-description").get_text()

            authors[author] = {
                "fullname": fullname,
                "born_date": born_date,
                "born_location": born_location,
                "description": description
            }

    page += 1

# збереження у файли
with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(quotes, f, ensure_ascii=False, indent=2)

with open("authors.json", "w", encoding="utf-8") as f:
    json.dump(list(authors.values()), f, ensure_ascii=False, indent=2)
