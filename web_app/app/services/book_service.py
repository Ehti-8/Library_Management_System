from app.utils.db import DatabaseConnection
from app.models.book import Book

class BookService:
    def __init__(self, db_path=None):
        if db_path:
            self.db = DatabaseConnection(db_path=db_path)
        else:
            self.db = DatabaseConnection()

    def add_book(self, title, author, price, stock=1):
        query = "INSERT INTO books (title, author, price, stock) VALUES (?, ?, ?, ?)"
        success, result = self.db.execute_query(query, (title, author, price, stock))
        return success

    def get_all_books(self):
        query = "SELECT * FROM books"
        data = self.db.fetch_all(query)
        return [Book.from_dict(dict(row)) for row in data]

    def get_book_by_id(self, book_id):
        query = "SELECT * FROM books WHERE id = ?"
        data = self.db.fetch_one(query, (book_id,))
        if data:
            return Book.from_dict(dict(data))
        return None

    def search_books(self, search_term):
        query = "SELECT * FROM books WHERE title LIKE ? OR author LIKE ?"
        like_term = f"%{search_term}%"
        data = self.db.fetch_all(query, (like_term, like_term))
        return [Book.from_dict(dict(row)) for row in data]

    def update_book(self, book_id, title, author, price, stock):
        query = "UPDATE books SET title = ?, author = ?, price = ?, stock = ? WHERE id = ?"
        success, _ = self.db.execute_query(query, (title, author, price, stock, book_id))
        return success

    def delete_book(self, book_id):
        query = "DELETE FROM books WHERE id = ?"
        success, _ = self.db.execute_query(query, (book_id,))
        return success
