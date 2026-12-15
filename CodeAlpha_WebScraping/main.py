"""CodeAlpha Task 1: Web Scraping.

Scrapes book title, price, rating and availability from
https://books.toscrape.com/ (a practice website made for scraping)
and saves the result to books.csv.
"""

import csv
import time

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def scrape_page(page_number):
    """Return a list of books from one catalogue page."""
    url = BASE_URL.format(page_number)
    response = requests.get(url, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    books = []

    for card in soup.select("article.product_pod"):
        title = card.h3.a["title"]
        price_text = card.select_one("p.price_color").text.strip()
        price = float(price_text.replace("£", "").replace("Â", ""))
        rating_word = card.select_one("p.star-rating")["class"][1]
        availability = card.select_one("p.availability").text.strip()

        books.append(
            {
                "title": title,
                "price_gbp": price,
                "rating": RATING_WORDS.get(rating_word, 0),
                "availability": availability,
            }
        )

    return books


def main():
    all_books = []

    # The site has 50 catalogue pages with 20 books each.
    for page in range(1, 51):
        books = scrape_page(page)
        all_books.extend(books)
        print(f"Page {page}: {len(books)} books scraped")
        time.sleep(0.3)  # small pause, so we do not overload the site

    with open("books.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["title", "price_gbp", "rating", "availability"]
        )
        writer.writeheader()
        writer.writerows(all_books)

    print(f"\nDone. Total books saved in books.csv: {len(all_books)}")


if __name__ == "__main__":
    main()
