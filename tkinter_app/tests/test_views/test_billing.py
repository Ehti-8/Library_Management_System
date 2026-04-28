import unittest
import tkinter as tk
from app.views.billing import BillingView
from app.main import LibraryApp
from app.models.user import User

class TestBillingView(unittest.TestCase):
    def setUp(self):
        self.root = LibraryApp()
        self.root.current_user = User(id=1, username="testadmin", password="hashed", role="admin")
        self.view = BillingView(self.root.container, self.root)

    def test_billing_view_creation(self):
        self.assertIsInstance(self.view, tk.Frame)
        self.assertIsNotNone(self.view.entry_book_id)

    def tearDown(self):
        self.root.destroy()

if __name__ == '__main__':
    unittest.main()
