"""SQLite database helpers for the Task 3 Flask Books API."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

DEFAULT_SEED_BOOKS: list[dict[str, Any]] = [
    {
        "title": "A Light in the Attic",
        "price_gbp": 51.77,
        "currency": "GBP",
        "rating": 3,
        "in_stock": True,
        "availability": "In stock",
        "url": "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    },
    {
        "title": "Tipping the Velvet",
        "price_gbp": 53.74,
        "currency": "GBP",
        "rating": 1,
        "in_stock": True,
        "availability": "In stock",
        "url": "https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html",
    },
    {
        "title": "Sapiens: A Brief History of Humankind",
        "price_gbp": 54.23,
        "currency": "GBP",
        "rating": 5,
        "in_stock": True,
        "availability": "In stock",
        "url": "https://books.toscrape.com/catalogue/sapiens-a-brief-history-of-humankind_996/index.html",
    },
]


def get_connection(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "title": row["title"],
        "price_gbp": row["price_gbp"],
        "currency": row["currency"],
        "rating": row["rating"],
        "in_stock": bool(row["in_stock"]),
        "availability": row["availability"],
        "url": row["url"],
        "created_at": row["created_at"],
    }


def init_db(db_path: Path, seed_json_path: Path | None = None) -> None:
    """Create the books table and seed initial records when empty."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                price_gbp REAL NOT NULL,
                currency TEXT NOT NULL DEFAULT 'GBP',
                rating INTEGER NOT NULL CHECK(rating BETWEEN 0 AND 5),
                in_stock INTEGER NOT NULL DEFAULT 1,
                availability TEXT NOT NULL DEFAULT 'In stock',
                url TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        existing = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        if existing == 0:
            records = DEFAULT_SEED_BOOKS
            if seed_json_path and seed_json_path.exists():
                loaded = json.loads(seed_json_path.read_text(encoding="utf-8"))
                if isinstance(loaded, list) and loaded:
                    records = loaded

            conn.executemany(
                """
                INSERT INTO books (title, price_gbp, currency, rating, in_stock, availability, url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        str(item["title"]).strip(),
                        float(item["price_gbp"]),
                        str(item.get("currency", "GBP")),
                        int(item.get("rating", 0)),
                        1 if item.get("in_stock", True) else 0,
                        str(item.get("availability", "In stock")),
                        str(item.get("url", "")),
                    )
                    for item in records
                ],
            )
        conn.commit()
