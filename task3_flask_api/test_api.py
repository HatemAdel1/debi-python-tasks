"""Integration tests for the Task 3 Flask Books REST API."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from task3_flask_api.app import create_app


@pytest.fixture()
def client(tmp_path: Path):
    seed_file = tmp_path / "seed_books.json"
    seed_file.write_text(
        json.dumps(
            [
                {
                    "title": "Clean Code",
                    "price_gbp": 30.0,
                    "currency": "GBP",
                    "rating": 5,
                    "in_stock": True,
                    "availability": "In stock",
                    "url": "https://example.com/clean-code",
                },
                {
                    "title": "Python Crash Course",
                    "price_gbp": 20.5,
                    "currency": "GBP",
                    "rating": 4,
                    "in_stock": False,
                    "availability": "Out of stock",
                    "url": "https://example.com/python",
                },
            ]
        ),
        encoding="utf-8",
    )
    app = create_app(
        {
            "TESTING": True,
            "DB_PATH": tmp_path / "test_books.db",
            "SEED_JSON": seed_file,
        }
    )
    return app.test_client()


def test_index_and_health(client) -> None:
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["service"] == "Books REST API"

    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.get_json() == {"status": "ok"}


def test_list_and_filter_books(client) -> None:
    res = client.get("/api/books")
    assert res.status_code == 200
    data = res.get_json()
    assert data["total"] == 2
    assert len(data["items"]) == 2

    filtered = client.get("/api/books?search=python&in_stock=false&max_price=25")
    assert filtered.status_code == 200
    items = filtered.get_json()["items"]
    assert len(items) == 1
    assert items[0]["title"] == "Python Crash Course"

    bad = client.get("/api/books?min_rating=abc")
    assert bad.status_code == 400


def test_crud_lifecycle(client) -> None:
    # Create
    created = client.post(
        "/api/books",
        json={"title": "Flask Web Development", "price_gbp": 28.99, "rating": 5, "in_stock": True},
    )
    assert created.status_code == 201
    book = created.get_json()
    book_id = book["id"]
    assert book["title"] == "Flask Web Development"
    assert book["currency"] == "GBP"

    # Read
    fetched = client.get(f"/api/books/{book_id}")
    assert fetched.status_code == 200
    assert fetched.get_json()["price_gbp"] == 28.99

    # Patch
    patched = client.patch(f"/api/books/{book_id}", json={"price_gbp": 24.5, "rating": 4})
    assert patched.status_code == 200
    assert patched.get_json()["price_gbp"] == 24.5
    assert patched.get_json()["title"] == "Flask Web Development"

    # Put
    replaced = client.put(
        f"/api/books/{book_id}",
        json={"title": "Fluent Python", "price_gbp": 45.0, "rating": 5, "in_stock": False},
    )
    assert replaced.status_code == 200
    assert replaced.get_json()["title"] == "Fluent Python"
    assert replaced.get_json()["in_stock"] is False

    # Delete
    deleted = client.delete(f"/api/books/{book_id}")
    assert deleted.status_code == 200
    assert deleted.get_json()["deleted"] is True

    # Missing after delete
    missing = client.get(f"/api/books/{book_id}")
    assert missing.status_code == 404


def test_validation_and_not_found(client) -> None:
    assert client.post("/api/books", json={"title": ""}).status_code == 400
    assert client.post("/api/books", json={"title": "X", "price_gbp": -1}).status_code == 400
    assert client.post("/api/books", json={"title": "X", "price_gbp": 10, "rating": 9}).status_code == 400
    assert client.patch("/api/books/1", json={}).status_code == 400
    assert client.put("/api/books/999", json={"title": "Ghost", "price_gbp": 1}).status_code == 404
    assert client.delete("/api/books/999").status_code == 404


def test_stats_endpoint(client) -> None:
    res = client.get("/api/stats")
    assert res.status_code == 200
    stats = res.get_json()
    assert stats["total_books"] == 2
    assert stats["in_stock_count"] == 1
    assert stats["avg_price_gbp"] == 25.25
    assert stats["by_rating"] == {"4": 1, "5": 1}
