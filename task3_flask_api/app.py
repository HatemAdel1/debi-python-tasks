from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory list of books (acts as a simple database)
books = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin", "price": 30.0},
    {"id": 2, "title": "Python Crash Course", "author": "Eric Matthes", "price": 25.0},
    {"id": 3, "title": "Automate the Boring Stuff with Python", "author": "Al Sweigart", "price": 20.0},
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the Simple Books API"})


@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)


@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404


@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json(silent=True)
    if not data or "title" not in data:
        return jsonify({"error": "Book title is required"}), 400

    new_id = books[-1]["id"] + 1 if books else 1
    new_book = {
        "id": new_id,
        "title": data["title"],
        "author": data.get("author", "Unknown"),
        "price": data.get("price", 0.0),
    }
    books.append(new_book)
    return jsonify(new_book), 201


@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json(silent=True) or {}
    for book in books:
        if book["id"] == book_id:
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            book["price"] = data.get("price", book["price"])
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404


@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Book deleted successfully"})
    return jsonify({"error": "Book not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
