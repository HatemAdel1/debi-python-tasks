# Python Tasks (LeetCode + Web Scraping + Flask API)

Complete solution for all 3 requested tasks:

1. **Task 1 — 10 LeetCode Problems (`task1_leetcode/`)**
   - 10 clean Python solutions with approach notes, time/space complexity, and `pytest` unit tests.
2. **Task 2 — Web Scraping with Postman & Python (`task2_web_scraping/`)**
   - Target site: [Books to Scrape](https://books.toscrape.com/) (open educational scraping site).
   - Ready-to-import Postman v2.1 collection (`web_scraping.postman_collection.json`) with `cheerio` parsing tests and Postman HTML Visualizer.
   - Python scraper (`scraper.py`) exporting structured data to `output/books.json` and `output/books.csv` (60 books scraped across 3 pages).
3. **Task 3 — REST API using Flask (`task3_flask_api/`)**
   - Full CRUD Flask + SQLite REST API seeded automatically from Task 2's scraped `books.json`.
   - Filtering, pagination, validation, summary stats (`/api/stats`), JSON error handling, `pytest` tests, and Postman collection (`flask_api.postman_collection.json`).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Everything

```bash
# Run all automated tests
python -m pytest -v

# Re-run scraper
python task2_web_scraping/scraper.py --pages 3

# Run Flask API
python task3_flask_api/app.py
```

## Push to GitLab / GitHub

```bash
git remote add origin <your-gitlab-or-github-repo-url>
git branch -M main
git push -u origin main
```
