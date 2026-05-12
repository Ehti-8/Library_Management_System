import unittest
from unittest.mock import patch, MagicMock
from app.services.auth import AuthService
from app.models.user import User
from app.utils.db import initialize_db

import tempfile
import os

class TestAuthService(unittest.TestCase):
    def setUp(self):
        self.fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(self.fd)
        initialize_db(self.db_path)
        self.auth_service = AuthService(db_path=self.db_path)

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_hash_password(self):
        password = "testpassword"
        hashed = self.auth_service._hash_password(password)
        self.assertNotEqual(password, hashed)
        self.assertEqual(len(hashed), 64) # SHA256 length

    def test_register_user(self):
        result = self.auth_service.register_user("newuser", "pass123")
        self.assertTrue(result)
        
        # Verify user exists
        user = self.auth_service.login("newuser", "pass123")
        self.assertIsNotNone(user)

    def test_login_success(self):
        # Admin is auto-inserted during initialize_db
        user = self.auth_service.login("admin", "admin123")
        self.assertIsInstance(user, User)
        self.assertEqual(user.username, "admin")

    def test_login_failure(self):
        user = self.auth_service.login("admin", "wrongpass")
        self.assertIsNone(user)

    def test_login_with_wrong_password(self):
    """This test intentionally fails to demonstrate failure detection"""
    result = self.auth_service.login("admin", "wrongpassword")
    self.assertTrue(result, "Expected login to succeed but it failed")  # Will FAIL

if __name__ == '__main__':
    unittest.main()
