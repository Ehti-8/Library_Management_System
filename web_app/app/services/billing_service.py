from app.utils.db import DatabaseConnection
from app.models.transaction import Transaction

class BillingService:
    def __init__(self, db_path=None):
        if db_path:
            self.db = DatabaseConnection(db_path=db_path)
        else:
            self.db = DatabaseConnection()

    def issue_book(self, book_id, user_id):
        """Issue a book if it is in stock."""
        # Check stock
        check_query = "SELECT stock FROM books WHERE id = ?"
        book_data = self.db.fetch_one(check_query, (book_id,))
        
        if not book_data or book_data['stock'] <= 0:
            return False, "Book not available in stock."

        # Reduce stock
        update_stock = "UPDATE books SET stock = stock - 1 WHERE id = ?"
        self.db.execute_query(update_stock, (book_id,))

        # Record transaction
        trans_query = "INSERT INTO transactions (book_id, user_id, type) VALUES (?, ?, 'issue')"
        success, result = self.db.execute_query(trans_query, (book_id, user_id))
        
        if success:
            return True, "Book issued successfully."
        return False, "Failed to record transaction."

    def return_book(self, book_id, user_id):
        """Return a book and increase stock."""
        # Check if user actually issued this book
        check_trans = "SELECT id FROM transactions WHERE book_id = ? AND user_id = ? AND type = 'issue' ORDER BY transaction_date DESC LIMIT 1"
        trans_data = self.db.fetch_one(check_trans, (book_id, user_id))
        
        if not trans_data:
            return False, "No record found for this user issuing this book."

        # Increase stock
        update_stock = "UPDATE books SET stock = stock + 1 WHERE id = ?"
        self.db.execute_query(update_stock, (book_id,))

        # Record return transaction
        trans_query = "INSERT INTO transactions (book_id, user_id, type) VALUES (?, ?, 'return')"
        success, result = self.db.execute_query(trans_query, (book_id, user_id))
        
        if success:
            return True, "Book returned successfully."
        return False, "Failed to record transaction."

    def get_all_transactions(self):
        query = """
            SELECT t.id, b.title as book_title, u.username, t.transaction_date, t.type
            FROM transactions t
            JOIN books b ON t.book_id = b.id
            JOIN users u ON t.user_id = u.id
            ORDER BY t.transaction_date DESC
        """
        data = self.db.fetch_all(query)
        return [dict(row) for row in data]
        
    def search_transactions(self, search_term):
        query = """
            SELECT t.id, b.title as book_title, u.username, t.transaction_date, t.type
            FROM transactions t
            JOIN books b ON t.book_id = b.id
            JOIN users u ON t.user_id = u.id
            WHERE b.title LIKE ? OR u.username LIKE ?
            ORDER BY t.transaction_date DESC
        """
        like_term = f"%{search_term}%"
        data = self.db.fetch_all(query, (like_term, like_term))
        return [dict(row) for row in data]
