# Library Management System

A fully functional, professional desktop application developed using Python, Tkinter, and SQLite. This project demonstrates clean architecture, CRUD operations, unit testing, and production-level coding practices.

## Features

* **Zero-Setup Database:** Uses Python's built-in `sqlite3` to automatically create and initialize the local database file (`app/utils/library.db`) on the first run.
* **User Authentication System:** Secure login and session management. Default admin user is auto-created.
* **Dashboard:** Centralized navigation hub.
* **Book Management (CRUD):** Add, View, Update, and Delete books.
* **Billing System:** Issue and return books with stock management.
* **Reports:** View all transactions with search capabilities.
* **Modern UI:** Responsive and clean Tkinter interface.

## Technology Stack

* Python 3.x
* Tkinter (built-in GUI library)
* SQLite via `sqlite3` (built-in Database)
* `unittest` (built-in Testing framework)

## Setup Instructions

### 1. Environment Setup
1. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
2. Install dependencies (currently only `pillow` if images are needed):
   ```bash
   pip install -r requirements.txt
   ```

### 2. Run the Application
Start the application from the root directory:
```bash
python -m app.main
```
**Note:** The system will automatically ensure a default admin user exists upon first launch:
* **Username:** `admin`
* **Password:** `admin123`

## Testing Guide

The project includes unit tests for both services (business logic) and views (UI components). Tests run against an in-memory SQLite database (`:memory:`) to ensure no side effects on your real data.
Run all tests using the built-in `unittest` discover module:

```bash
python -m unittest discover tests
```

## GitHub Workflow Strategy

This project is structured for a professional branch-based workflow:

1. **main**: The production-ready code.
2. **dev**: The active development branch where features are integrated.
3. **feature branches**: Created from `dev` for specific tasks (e.g., `feature/login-ui`, `feature/book-crud`).

**Example Workflow:**
```bash
# Start a new feature
git checkout dev
git pull origin dev
git checkout -b feature/billing-system

# Make changes and commit
git add .
git commit -m "feat: implemented issue and return book functionality"

# Push and merge
git push origin feature/billing-system
# (Open a Pull Request to dev on GitHub)
```
