from task3_flask_api.app import app, books


def setup_function():
    books[:] = [
        {"id": 1, "title": "Clean Code", "author": "Robert C. Martin", "price": 30.0},
        {"id": 2, "title": "Python Crash Course", "author": "Eric Matthes", "price": 25.0},
        {"id": 3, "title": "Automate the Boring Stuff with Python", "author": "Al Sweigart", "price": 20.0},
    ]


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Welcome to the Simple Books API"


def test_get_all_books():
    client = app.test_client()
    response = client.get("/books")
    assert response.status_code == 200
    assert len(response.get_json()) == 3


def test_get_single_book():
    client = app.test_client()
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Clean Code"

    not_found = client.get("/books/99")
    assert not_found.status_code == 404


def test_add_book():
    client = app.test_client()
    response = client.post(
        "/books",
        json={"title": "Learning Python", "author": "Mark Lutz", "price": 35.0},
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["id"] == 4
    assert data["title"] == "Learning Python"

    bad_request = client.post("/books", json={"author": "No Title"})
    assert bad_request.status_code == 400


def test_update_book():
    client = app.test_client()
    response = client.put(
        "/books/1",
        json={"title": "Clean Code (Updated)", "price": 28.0},
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["title"] == "Clean Code (Updated)"
    assert data["price"] == 28.0
    assert data["author"] == "Robert C. Martin"

    not_found = client.put("/books/99", json={"title": "Missing"})
    assert not_found.status_code == 404


def test_delete_book():
    client = app.test_client()
    response = client.delete("/books/1")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Book deleted successfully"

    not_found = client.delete("/books/99")
    assert not_found.status_code == 404
