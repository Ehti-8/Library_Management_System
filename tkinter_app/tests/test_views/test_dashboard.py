import unittest
import tkinter as tk
from app.views.dashboard import DashboardView
from app.main import LibraryApp
from app.models.user import User

class TestDashboardView(unittest.TestCase):
    def setUp(self):
        self.root = LibraryApp()
        self.root.current_user = User(id=1, username="testadmin", password="hashed", role="admin")
        self.view = DashboardView(self.root.container, self.root)

    def test_dashboard_view_creation(self):
        self.assertIsInstance(self.view, tk.Frame)
        # Verify it has some child widgets
        self.assertTrue(len(self.view.winfo_children()) > 0)

    def tearDown(self):
        self.root.destroy()

if __name__ == '__main__':
    unittest.main()
