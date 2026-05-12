import hashlib
from app.utils.db import DatabaseConnection
from app.models.user import User

class AuthService:
    def __init__(self, db_path=None):
        if db_path:
            self.db = DatabaseConnection(db_path=db_path)
        else:
            self.db = DatabaseConnection()

    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, username, password, role='admin'):
        """Registers a new user. Mostly used for testing or initial setup."""
        hashed_password = self._hash_password(password)
        query = "INSERT INTO users (username, password, role) VALUES (?, ?, ?)"
        success, result = self.db.execute_query(query, (username, hashed_password, role))
        return success

    def login(self, username, password):
        """Authenticates a user and returns a User object if successful."""
        hashed_password = self._hash_password(password)
        query = "SELECT * FROM users WHERE username = ? AND password = ?"
        data = self.db.fetch_one(query, (username, hashed_password))
        
        if data:
            return User.from_dict(dict(data))
        
        # Fallback for plain text password testing (optional)
        query_plain = "SELECT * FROM users WHERE username = ? AND password = ?"
        data_plain = self.db.fetch_one(query_plain, (username, password))
        if data_plain:
            return User.from_dict(dict(data_plain))
            
        return None
