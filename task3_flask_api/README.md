# Task 3: Books REST API (Flask + SQLite)

Full CRUD REST API built with Flask and SQLite. On first start, the database automatically seeds from `task2_web_scraping/output/books.json` (falling back to sample books if run standalone).

## Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Service info and endpoint directory |
| `GET` | `/api/health` | Health check |
| `GET` | `/api/books` | List books (`search`, `min_rating`, `max_price`, `in_stock`, `limit`, `offset`) |
| `GET` | `/api/books/<id>` | Get one book by ID |
| `POST` | `/api/books` | Create a new book |
| `PUT` | `/api/books/<id>` | Replace a book |
| `PATCH` | `/api/books/<id>` | Partially update a book |
| `DELETE` | `/api/books/<id>` | Delete a book |
| `GET` | `/api/stats` | Total books, stock count, price stats, and rating breakdown |

## Run Locally

```bash
python task3_flask_api/app.py
```

Server starts at `http://127.0.0.1:5000`. Import `flask_api.postman_collection.json` into Postman to test every endpoint.

## Run Tests

```bash
python -m pytest task3_flask_api/test_api.py -v
```
