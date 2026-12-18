"""Unit tests for the Books to Scrape HTML parser and exporter."""

from __future__ import annotations

from pathlib import Path

import pytest

from task2_web_scraping.scraper import parse_books_page, parse_price, parse_rating, save_results

SAMPLE_HTML = """
<html>
  <body>
    <article class="product_pod">
      <p class="star-rating Three"></p>
      <h3><a href="a-light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light in the ...</a></h3>
      <div class="product_price">
        <p class="price_color">£51.77</p>
        <p class="instock availability">
          <i class="icon-ok"></i>
          In stock
        </p>
      </div>
    </article>
    <article class="product_pod">
      <p class="star-rating Five"></p>
      <h3><a href="tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping the Velvet</a></h3>
      <div class="product_price">
        <p class="price_color">£53.74</p>
        <p class="instock availability">
          Out of stock
        </p>
      </div>
    </article>
  </body>
</html>
"""


def test_parse_price() -> None:
    assert parse_price("£51.77") == 51.77
    assert parse_price("Â£12.00") == 12.0
    with pytest.raises(ValueError):
        parse_price("free")


def test_parse_rating() -> None:
    assert parse_rating(["star-rating", "Four"]) == 4
    assert parse_rating(["star-rating"]) == 0


def test_parse_books_page() -> None:
    books = parse_books_page(SAMPLE_HTML, page_url="https://books.toscrape.com/catalogue/page-1.html")
    assert len(books) == 2
    assert books[0]["title"] == "A Light in the Attic"
    assert books[0]["price_gbp"] == 51.77
    assert books[0]["rating"] == 3
    assert books[0]["in_stock"] is True
    assert books[0]["url"] == "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    assert books[1]["in_stock"] is False
    assert books[1]["rating"] == 5


def test_save_results(tmp_path: Path) -> None:
    books = parse_books_page(SAMPLE_HTML)
    for book in books:
        book["page"] = 1
    json_path, csv_path = save_results(books, tmp_path)
    assert json_path.exists()
    assert csv_path.exists()
    assert "A Light in the Attic" in json_path.read_text(encoding="utf-8")
    csv_lines = csv_path.read_text(encoding="utf-8").splitlines()
    assert len(csv_lines) == 3
