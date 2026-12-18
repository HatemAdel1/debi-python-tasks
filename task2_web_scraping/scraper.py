"""Web scraper for https://books.toscrape.com/ (educational scraping sandbox).

Fetches book listings across multiple catalogue pages, extracts structured
fields, and exports the results to JSON and CSV files.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def parse_price(raw_price: str) -> float:
    """Extract numeric price from strings like '£51.77'."""
    match = re.search(r"\d+(?:\.\d+)?", raw_price)
    if not match:
        raise ValueError(f"Could not parse price from {raw_price!r}")
    return float(match.group(0))


def parse_rating(classes: list[str]) -> int:
    """Convert star-rating CSS classes (e.g. ['star-rating', 'Three']) to int."""
    for cls in classes:
        if cls in RATING_MAP:
            return RATING_MAP[cls]
    return 0


def parse_books_page(html: str, page_url: str = BASE_URL) -> list[dict[str, Any]]:
    """Parse all book cards from a Books to Scrape listing page."""
    soup = BeautifulSoup(html, "html.parser")
    books: list[dict[str, Any]] = []

    for article in soup.select("article.product_pod"):
        title_link = article.select_one("h3 a")
        price_el = article.select_one("p.price_color")
        availability_el = article.select_one("p.instock.availability")
        rating_el = article.select_one("p.star-rating")

        if title_link is None or price_el is None:
            continue

        title = (title_link.get("title") or title_link.get_text(strip=True)).strip()
        href = str(title_link.get("href") or "")
        availability_text = (
            availability_el.get_text(" ", strip=True) if availability_el else "Unknown"
        )
        rating_classes = list(rating_el.get("class") or []) if rating_el else []

        books.append(
            {
                "title": title,
                "price_gbp": parse_price(price_el.get_text(strip=True)),
                "currency": "GBP",
                "rating": parse_rating(rating_classes),
                "in_stock": "in stock" in availability_text.lower(),
                "availability": availability_text,
                "url": urljoin(page_url, href),
            }
        )

    return books


def scrape_books(pages: int = 3, timeout: int = 15) -> list[dict[str, Any]]:
    """Fetch ``pages`` catalogue pages from books.toscrape.com."""
    if pages < 1 or pages > 50:
        raise ValueError("pages must be between 1 and 50.")

    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "PythonTasksScraper/1.0 (educational project)",
            "Accept": "text/html,application/xhtml+xml",
        }
    )

    all_books: list[dict[str, Any]] = []
    for page_num in range(1, pages + 1):
        url = (
            urljoin(BASE_URL, "catalogue/page-1.html")
            if page_num == 1
            else urljoin(BASE_URL, f"catalogue/page-{page_num}.html")
        )
        response = session.get(url, timeout=timeout)
        response.raise_for_status()
        response.encoding = "utf-8"

        page_books = parse_books_page(response.text, page_url=url)
        for book in page_books:
            book["page"] = page_num
        all_books.extend(page_books)

    return all_books


def save_results(books: list[dict[str, Any]], output_dir: Path) -> tuple[Path, Path]:
    """Write scraped book records to JSON and CSV files."""
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "books.json"
    csv_path = output_dir / "books.csv"

    json_path.write_text(json.dumps(books, indent=2, ensure_ascii=False), encoding="utf-8")

    fieldnames = ["title", "price_gbp", "currency", "rating", "in_stock", "availability", "page", "url"]
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    return json_path, csv_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape books from books.toscrape.com")
    parser.add_argument("--pages", type=int, default=3, help="Number of pages to scrape (1-50)")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).parent / "output",
        help="Directory to write books.json and books.csv",
    )
    args = parser.parse_args()

    books = scrape_books(pages=args.pages)
    json_path, csv_path = save_results(books, args.output_dir)
    print(f"Scraped {len(books)} books across {args.pages} page(s).")
    print(f"JSON: {json_path}")
    print(f"CSV:  {csv_path}")


if __name__ == "__main__":
    main()
