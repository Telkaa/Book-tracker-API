from flask import Flask, jsonify, request
import os
import  json


app = Flask(__name__)

DATA_FILE = "books.json"

def load_book():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE,"r") as books:
        return json.load(books)


def save_books(new_book):
    with open(DATA_FILE, "w") as books:
        json.dump(new_book,books)



@app.route("/home")
def home():
    return ('Hi,This is my website,where you can see list of books that i recommend. '
            'you can see the whole list of the books on page (/books). '
            'you can also see the detailed page of the book that you would like(/details). '
            'you can delete a book(/delete), add a book to the list(/add_book),or change it"s details by providing the book"s id')


@app.route("/books")
def all_books():
    books = load_book()
    return jsonify(books)


@app.route("/add_book", methods=['POST'])
def add_book():
    data = request.get_json()
    books = load_book()
    new_book = {
        "title": data.get("title"),
        "author": data.get("author"),
        "rate":  data.get("rate"),
        "status": data.get("status"),
        "id": len(books) + 1
    }
    books.append(new_book)
    save_books(books)
    return jsonify(new_book)


@app.route("/details/<int:book_id>")
def detailed_book(book_id):
    books = load_book()

    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": f"Book with ID {book_id} not found"}), 404


@app.route("/delete/<int:book_id>", methods = ['DELETE'])
def delete_book(book_id):
    books = load_book()
    books_len = len(books)

    updated_books = [book for book in books if book["id"] != book_id]

    if len(updated_books) < books_len:
        save_books(updated_books)
        return jsonify({"message": f"Book with ID {book_id} deleted successfully."}), 200
    else:
        return jsonify({"error": f"Book with ID {book_id} not found."}), 404


@app.route("/edit_books/<int:book_id>", methods=['PUT'])
def edit_book(book_id):
    books = load_book()
    new_data = request.json

    for book in books:
        if book["id"] == book_id:
            book["title"] = new_data.get("title")
            book["author"] = new_data.get("author")
            book["rate"] = new_data.get("rate")
            book["status"] = new_data.get("status")

            save_books(books)
            return jsonify({
                "message": f"Book with ID {book_id} updated successfully.",
                "book": book
            }), 200

    return jsonify({"error": f"Book with ID {book_id} not found!"}), 404




app.run(debug = True)