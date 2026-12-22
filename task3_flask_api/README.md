# Task 3: Simple Books REST API (Flask)

A beginner-friendly CRUD REST API built with Flask using a plain Python list to store books in memory (no database setup required).

## Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Welcome message |
| `GET` | `/books` | Get all books |
| `GET` | `/books/<id>` | Get a single book by ID |
| `POST` | `/books` | Add a new book |
| `PUT` | `/books/<id>` | Update an existing book |
| `DELETE` | `/books/<id>` | Delete a book |

## Run Locally

```bash
python task3_flask_api/app.py
```

The server starts at `http://127.0.0.1:5000`. You can import `flask_api.postman_collection.json` into Postman to test all 5 CRUD requests.

## Run Tests

```bash
python -m pytest task3_flask_api/test_api.py -v
```
