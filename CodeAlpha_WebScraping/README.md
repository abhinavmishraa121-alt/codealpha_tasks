# CodeAlpha Web Scraping

## Project overview
This project scrapes book data from **Books to Scrape**, a practice website created for web-scraping learning. It collects the book title, price, star rating and availability from all 50 catalogue pages and saves the data in `books.csv`.

## Tools used
- Python
- Requests
- BeautifulSoup
- CSV

## How to run
```bash
pip install -r requirements.txt
python main.py
```

After the script finishes, open `books.csv` to see the scraped dataset.

## What I learned
- How HTML structure is used to find data on a web page
- How to move through multiple pages of a website
- How to clean price and rating values before saving them
- How to save scraped data in a structured CSV file
