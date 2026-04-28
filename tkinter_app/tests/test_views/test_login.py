import unittest
import tkinter as tk
from app.views.login import LoginView
from app.main import LibraryApp

class TestLoginView(unittest.TestCase):
    def setUp(self):
        self.root = LibraryApp()
        self.view = LoginView(self.root.container, self.root)

    def test_login_view_creation(self):
        self.assertIsInstance(self.view, tk.Frame)
        self.assertIsNotNone(self.view.username_entry)
        self.assertIsNotNone(self.view.password_entry)

    def tearDown(self):
        self.root.destroy()

if __name__ == '__main__':
    unittest.main()
