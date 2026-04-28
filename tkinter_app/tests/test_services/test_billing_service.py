import unittest
from app.services.billing_service import BillingService
from app.services.book_service import BookService
from app.models.book import Book
from app.models.user import User
from app.utils.db import initialize_db, DatabaseConnection
import hashlib

import tempfile
import os

class TestBillingService(unittest.TestCase):
    def setUp(self):
        self.fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(self.fd)
        initialize_db(self.db_path)
        self.billing_service = BillingService(db_path=self.db_path)
        self.book_service = BookService(db_path=self.db_path)
        self.db = DatabaseConnection(db_path=self.db_path)
        
        # Add a test book
        self.book_service.add_book("Test Book", "Test Author", 19.99, 1)
        books = self.book_service.get_all_books()
        self.test_book_id = books[0].id
        
        # Admin user is auto-created with id=1
        self.test_user_id = 1

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_issue_book_success(self):
        success, msg = self.billing_service.issue_book(self.test_book_id, self.test_user_id)
        self.assertTrue(success)
        
        # Check stock reduced
        book = self.book_service.get_book_by_id(self.test_book_id)
        self.assertEqual(book.stock, 0)

    def test_issue_book_out_of_stock(self):
        # Issue first time
        self.billing_service.issue_book(self.test_book_id, self.test_user_id)
        
        # Try issuing again
        success, msg = self.billing_service.issue_book(self.test_book_id, self.test_user_id)
        self.assertFalse(success)
        self.assertEqual(msg, "Book not available in stock.")

    def test_return_book_success(self):
        self.billing_service.issue_book(self.test_book_id, self.test_user_id)
        
        success, msg = self.billing_service.return_book(self.test_book_id, self.test_user_id)
        self.assertTrue(success)
        
        # Check stock increased
        book = self.book_service.get_book_by_id(self.test_book_id)
        self.assertEqual(book.stock, 1)

if __name__ == '__main__':
    unittest.main()
