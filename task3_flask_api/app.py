"""Task 3: Books REST API built with Flask and SQLite.

Supports full CRUD operations, filtering, pagination, validation, summary
statistics, and clean JSON error responses. Automatically seeds from Task 2's
scraped ``books.json`` dataset when available.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

try:
    from .db import get_connection, init_db, row_to_dict
except ImportError:  # pragma: no cover - direct script execution
    from db import get_connection, init_db, row_to_dict

DEFAULT_DB_PATH = Path(__file__).parent / "books.db"
DEFAULT_SEED_JSON = Path(__file__).parent.parent / "task2_web_scraping" / "output" / "books.json"


def _validate_book_payload(data: Any, *, partial: bool = False) -> tuple[dict[str, Any], str | None]:
    if not isinstance(data, dict):
        return {}, "Request body must be a JSON object."

    cleaned: dict[str, Any] = {}

    if not partial or "title" in data:
        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return {}, "'title' must be a non-empty string."
        cleaned["title"] = title.strip()

    if not partial or "price_gbp" in data:
        price = data.get("price_gbp")
        if isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
            return {}, "'price_gbp' must be a non-negative number."
        cleaned["price_gbp"] = round(float(price), 2)

    if "currency" in data:
        currency = data["currency"]
        if not isinstance(currency, str) or not currency.strip():
            return {}, "'currency' must be a non-empty string."
        cleaned["currency"] = currency.strip().upper()
    elif not partial:
        cleaned["currency"] = "GBP"

    if "rating" in data:
        rating = data["rating"]
        if isinstance(rating, bool) or not isinstance(rating, int) or not (0 <= rating <= 5):
            return {}, "'rating' must be an integer between 0 and 5."
        cleaned["rating"] = rating
    elif not partial:
        cleaned["rating"] = 0

    if "in_stock" in data:
        if not isinstance(data["in_stock"], bool):
            return {}, "'in_stock' must be a boolean."
        cleaned["in_stock"] = 1 if data["in_stock"] else 0
    elif not partial:
        cleaned["in_stock"] = 1

    if "availability" in data:
        if not isinstance(data["availability"], str):
            return {}, "'availability' must be a string."
        cleaned["availability"] = data["availability"].strip()
    elif not partial:
        cleaned["availability"] = "In stock" if cleaned["in_stock"] else "Out of stock"

    if "url" in data:
        if not isinstance(data["url"], str):
            return {}, "'url' must be a string."
        cleaned["url"] = data["url"].strip()
    elif not partial:
        cleaned["url"] = ""

    if partial and not cleaned:
        return {}, "Provide at least one updatable field."

    return cleaned, None


def create_app(test_config: dict[str, Any] | None = None) -> Flask:
    app = Flask(__name__)
    db_path = Path(os.environ.get("BOOKS_DB_PATH", DEFAULT_DB_PATH))
    seed_json = DEFAULT_SEED_JSON
    app.config.from_mapping(DB_PATH=db_path, SEED_JSON=seed_json)

    if test_config:
        app.config.update(test_config)

    init_db(Path(app.config["DB_PATH"]), Path(app.config["SEED_JSON"]))

    def db() -> Any:
        return get_connection(Path(app.config["DB_PATH"]))

    @app.get("/")
    def index():
        return jsonify(
            {
                "service": "Books REST API",
                "version": "1.0.0",
                "endpoints": {
                    "health": "GET /api/health",
                    "list_books": "GET /api/books?search=&min_rating=&max_price=&in_stock=&limit=&offset=",
                    "get_book": "GET /api/books/<id>",
                    "create_book": "POST /api/books",
                    "update_book": "PUT /api/books/<id> | PATCH /api/books/<id>",
                    "delete_book": "DELETE /api/books/<id>",
                    "stats": "GET /api/stats",
                },
            }
        )

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/api/books")
    def list_books():
        conditions: list[str] = []
        params: list[Any] = []

        search = request.args.get("search", "").strip()
        if search:
            conditions.append("LOWER(title) LIKE ?")
            params.append(f"%{search.lower()}%")

        min_rating_raw = request.args.get("min_rating")
        if min_rating_raw is not None:
            try:
                min_rating = int(min_rating_raw)
            except ValueError:
                return jsonify({"error": "'min_rating' must be an integer."}), 400
            conditions.append("rating >= ?")
            params.append(min_rating)

        max_price_raw = request.args.get("max_price")
        if max_price_raw is not None:
            try:
                max_price = float(max_price_raw)
            except ValueError:
                return jsonify({"error": "'max_price' must be a number."}), 400
            conditions.append("price_gbp <= ?")
            params.append(max_price)

        in_stock_raw = request.args.get("in_stock")
        if in_stock_raw is not None:
            lowered = in_stock_raw.lower()
            if lowered in {"true", "1", "yes"}:
                conditions.append("in_stock = 1")
            elif lowered in {"false", "0", "no"}:
                conditions.append("in_stock = 0")
            else:
                return jsonify({"error": "'in_stock' must be true or false."}), 400

        try:
            limit = int(request.args.get("limit", 20))
            offset = int(request.args.get("offset", 0))
        except ValueError:
            return jsonify({"error": "'limit' and 'offset' must be integers."}), 400

        limit = max(1, min(limit, 100))
        offset = max(0, offset)

        where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
        with db() as conn:
            total = conn.execute(f"SELECT COUNT(*) FROM books {where_clause}", params).fetchone()[0]
            rows = conn.execute(
                f"SELECT * FROM books {where_clause} ORDER BY id ASC LIMIT ? OFFSET ?",
                [*params, limit, offset],
            ).fetchall()

        return jsonify(
            {
                "total": total,
                "limit": limit,
                "offset": offset,
                "items": [row_to_dict(row) for row in rows],
            }
        )

    @app.get("/api/books/<int:book_id>")
    def get_book(book_id: int):
        with db() as conn:
            row = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if row is None:
            return jsonify({"error": f"Book with id {book_id} not found."}), 404
        return jsonify(row_to_dict(row))

    @app.post("/api/books")
    def create_book():
        payload = request.get_json(silent=True)
        cleaned, error = _validate_book_payload(payload, partial=False)
        if error:
            return jsonify({"error": error}), 400

        with db() as conn:
            cursor = conn.execute(
                """
                INSERT INTO books (title, price_gbp, currency, rating, in_stock, availability, url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    cleaned["title"],
                    cleaned["price_gbp"],
                    cleaned["currency"],
                    cleaned["rating"],
                    cleaned["in_stock"],
                    cleaned["availability"],
                    cleaned["url"],
                ),
            )
            conn.commit()
            row = conn.execute("SELECT * FROM books WHERE id = ?", (cursor.lastrowid,)).fetchone()

        return jsonify(row_to_dict(row)), 201

    @app.route("/api/books/<int:book_id>", methods=["PUT", "PATCH"])
    def update_book(book_id: int):
        payload = request.get_json(silent=True)
        partial = request.method == "PATCH"
        cleaned, error = _validate_book_payload(payload, partial=partial)
        if error:
            return jsonify({"error": error}), 400

        assignments = ", ".join(f"{col} = ?" for col in cleaned)
        values = [*cleaned.values(), book_id]

        with db() as conn:
            existing = conn.execute("SELECT id FROM books WHERE id = ?", (book_id,)).fetchone()
            if existing is None:
                return jsonify({"error": f"Book with id {book_id} not found."}), 404

            conn.execute(f"UPDATE books SET {assignments} WHERE id = ?", values)
            conn.commit()
            row = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()

        return jsonify(row_to_dict(row))

    @app.delete("/api/books/<int:book_id>")
    def delete_book(book_id: int):
        with db() as conn:
            cursor = conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
            conn.commit()
        if cursor.rowcount == 0:
            return jsonify({"error": f"Book with id {book_id} not found."}), 404
        return jsonify({"deleted": True, "id": book_id})

    @app.get("/api/stats")
    def stats():
        with db() as conn:
            summary = conn.execute(
                """
                SELECT
                    COUNT(*) AS total_books,
                    COALESCE(ROUND(AVG(price_gbp), 2), 0) AS avg_price_gbp,
                    COALESCE(MIN(price_gbp), 0) AS min_price_gbp,
                    COALESCE(MAX(price_gbp), 0) AS max_price_gbp,
                    COALESCE(SUM(in_stock), 0) AS in_stock_count
                FROM books
                """
            ).fetchone()
            rating_rows = conn.execute(
                "SELECT rating, COUNT(*) AS count FROM books GROUP BY rating ORDER BY rating ASC"
            ).fetchall()

        return jsonify(
            {
                "total_books": summary["total_books"],
                "in_stock_count": summary["in_stock_count"],
                "avg_price_gbp": summary["avg_price_gbp"],
                "min_price_gbp": summary["min_price_gbp"],
                "max_price_gbp": summary["max_price_gbp"],
                "by_rating": {str(row["rating"]): row["count"] for row in rating_rows},
            }
        )

    @app.errorhandler(HTTPException)
    def handle_http_exception(exc: HTTPException):
        return jsonify({"error": exc.description}), exc.code

    @app.errorhandler(Exception)
    def handle_unexpected_exception(exc: Exception):
        app.logger.exception("Unhandled server error: %s", exc)
        return jsonify({"error": "Internal server error."}), 500

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=False)
