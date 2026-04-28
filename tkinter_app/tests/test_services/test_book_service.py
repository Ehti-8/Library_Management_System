import unittest
from app.services.book_service import BookService
from app.models.book import Book
from app.utils.db import initialize_db

import tempfile
import os

class TestBookService(unittest.TestCase):
    def setUp(self):
        self.fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(self.fd)
        initialize_db(self.db_path)
        self.book_service = BookService(db_path=self.db_path)

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_add_and_get_book(self):
        result = self.book_service.add_book("Python 101", "John Doe", 29.99, 5)
        self.assertTrue(result)
        
        books = self.book_service.get_all_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0].title, "Python 101")
        self.assertEqual(books[0].price, 29.99)

    def test_delete_book(self):
        self.book_service.add_book("Python 101", "John Doe", 29.99, 5)
        books = self.book_service.get_all_books()
        book_id = books[0].id
        
        result = self.book_service.delete_book(book_id)
        self.assertTrue(result)
        
        books_after = self.book_service.get_all_books()
        self.assertEqual(len(books_after), 0)

if __name__ == '__main__':
    unittest.main()
