# Task 2: Web Scraping (Python + Postman)

Target website: **https://books.toscrape.com/** (an open educational sandbox built specifically for practicing web scraping).

## Part A: Postman Collection (`web_scraping.postman_collection.json`)

1. Open Postman -> **Import** -> select `task2_web_scraping/web_scraping.postman_collection.json`.
2. Run the 4 requests in order:
   - `1. GET Homepage` — verifies status 200 and 20 book cards.
   - `2. GET Catalogue Page 1 (Extract & Visualize Books)` — parses titles, prices, ratings, and availability using Postman's built-in `cheerio` library, logs JSON in Postman Console, and renders an HTML table in the **Visualize** tab.
   - `3. GET Catalogue Page 2 (Pagination)` — confirms paginated scraping works.
   - `4. GET Book Detail Page` — extracts title, price, and UPC from an individual book page.

## Part B: Python Scraper (`scraper.py`)

Uses `requests` and `BeautifulSoup4` to scrape multiple catalogue pages and export both JSON and CSV files to `output/`.

### Run

```bash
python task2_web_scraping/scraper.py --pages 3
```

### Run Unit Tests

```bash
pytest task2_web_scraping/test_scraper.py -v
```
