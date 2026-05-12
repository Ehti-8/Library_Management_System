from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

from app.services.auth import AuthService
from app.services.book_service import BookService
from app.services.billing_service import BillingService

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Initialize Services
auth_service = AuthService()
book_service = BookService()
billing_service = BillingService()

# --- Authentication Decorator ---
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please log in to access this page.", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# --- Routes ---

@app.route('/', methods=['GET'])
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = auth_service.login(username, password)
        if user:
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            flash("Login successful!", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid credentials. Please try again.", "danger")
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    books = book_service.get_all_books()
    transactions = billing_service.get_all_transactions()
    
    total_books = len(books)
    total_stock = sum(book.stock for book in books)
    recent_transactions = transactions[:5]
    
    return render_template('dashboard.html', 
                           total_books=total_books, 
                           total_stock=total_stock, 
                           recent_transactions=recent_transactions)

# --- Book Management ---

@app.route('/books', methods=['GET', 'POST'])
@login_required
def books():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        price = float(request.form.get('price', 0))
        stock = int(request.form.get('stock', 1))
        
        if book_service.add_book(title, author, price, stock):
            flash(f"Book '{title}' added successfully!", "success")
        else:
            flash("Failed to add book.", "danger")
        return redirect(url_for('books'))
        
    search_term = request.args.get('search')
    if search_term:
        books_list = book_service.search_books(search_term)
    else:
        books_list = book_service.get_all_books()
        
    return render_template('books.html', books=books_list, search_term=search_term)

@app.route('/books/<int:book_id>/edit', methods=['POST'])
@login_required
def edit_book(book_id):
    title = request.form.get('title')
    author = request.form.get('author')
    price = float(request.form.get('price', 0))
    stock = int(request.form.get('stock', 1))
    
    if book_service.update_book(book_id, title, author, price, stock):
        flash(f"Book '{title}' updated successfully!", "success")
    else:
        flash("Failed to update book.", "danger")
    return redirect(url_for('books'))

@app.route('/books/<int:book_id>/delete', methods=['POST'])
@login_required
def delete_book(book_id):
    if book_service.delete_book(book_id):
        flash("Book deleted successfully!", "success")
    else:
        flash("Failed to delete book.", "danger")
    return redirect(url_for('books'))

# --- Billing / Transactions ---

@app.route('/billing', methods=['GET'])
@login_required
def billing():
    search_term = request.args.get('search')
    if search_term:
        transactions = billing_service.search_transactions(search_term)
    else:
        transactions = billing_service.get_all_transactions()
        
    return render_template('billing.html', transactions=transactions, search_term=search_term)

@app.route('/billing/issue', methods=['POST'])
@login_required
def issue_book():
    book_id = request.form.get('book_id')
    
    # We will issue the book to the currently logged in user for simplicity
    user_id = session.get('user_id')
    
    success, msg = billing_service.issue_book(book_id, user_id)
    if success:
        flash(msg, "success")
    else:
        flash(msg, "danger")
        
    return redirect(url_for('billing'))

@app.route('/billing/return', methods=['POST'])
@login_required
def return_book():
    book_id = request.form.get('book_id')
    user_id = session.get('user_id')
    
    success, msg = billing_service.return_book(book_id, user_id)
    if success:
        flash(msg, "success")
    else:
        flash(msg, "danger")
        
    return redirect(url_for('billing'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
