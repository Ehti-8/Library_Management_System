import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import StyleGuide
from app.services.book_service import BookService

class BooksView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleGuide.BG_COLOR)
        self.controller = controller
        self.book_service = BookService()
        
        self.create_widgets()
        self.load_books()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self, bg=StyleGuide.WHITE, height=60)
        header_frame.pack(fill="x")
        
        tk.Label(header_frame, text="Manage Books", bg=StyleGuide.WHITE, font=StyleGuide.FONT_HEADER).pack(side="left", padx=20, pady=15)
        
        back_btn = tk.Button(header_frame, text="Back to Dashboard", command=self.go_back, **StyleGuide.get_button_style("secondary"))
        back_btn.pack(side="right", padx=20, pady=15)

        # Content Split
        content_frame = tk.Frame(self, bg=StyleGuide.BG_COLOR)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Left Panel - Form
        form_frame = tk.Frame(content_frame, bg=StyleGuide.WHITE, relief="solid", bd=1, padx=20, pady=20, width=300)
        form_frame.pack(side="left", fill="y", padx=(0, 20))
        form_frame.pack_propagate(False)

        tk.Label(form_frame, text="Book Details", bg=StyleGuide.WHITE, font=StyleGuide.FONT_HEADER).pack(pady=(0, 20))

        # Form Fields
        self.book_id_var = tk.StringVar() # Hidden ID
        
        tk.Label(form_frame, text="Title", bg=StyleGuide.WHITE).pack(anchor="w")
        self.entry_title = tk.Entry(form_frame, **StyleGuide.get_entry_style())
        self.entry_title.pack(fill="x", pady=(0, 10))

        tk.Label(form_frame, text="Author", bg=StyleGuide.WHITE).pack(anchor="w")
        self.entry_author = tk.Entry(form_frame, **StyleGuide.get_entry_style())
        self.entry_author.pack(fill="x", pady=(0, 10))

        tk.Label(form_frame, text="Price", bg=StyleGuide.WHITE).pack(anchor="w")
        self.entry_price = tk.Entry(form_frame, **StyleGuide.get_entry_style())
        self.entry_price.pack(fill="x", pady=(0, 10))

        tk.Label(form_frame, text="Stock", bg=StyleGuide.WHITE).pack(anchor="w")
        self.entry_stock = tk.Entry(form_frame, **StyleGuide.get_entry_style())
        self.entry_stock.pack(fill="x", pady=(0, 20))

        # Buttons
        btn_frame = tk.Frame(form_frame, bg=StyleGuide.WHITE)
        btn_frame.pack(fill="x")
        
        tk.Button(btn_frame, text="Add", command=self.add_book, **StyleGuide.get_button_style("primary")).pack(side="left", expand=True, padx=2)
        tk.Button(btn_frame, text="Update", command=self.update_book, **StyleGuide.get_button_style("secondary")).pack(side="left", expand=True, padx=2)
        tk.Button(btn_frame, text="Clear", command=self.clear_form, **StyleGuide.get_button_style("secondary")).pack(side="left", expand=True, padx=2)
        tk.Button(btn_frame, text="Delete", command=self.delete_book, **StyleGuide.get_button_style("danger")).pack(side="left", expand=True, padx=2)

        # Right Panel - Table
        table_frame = tk.Frame(content_frame, bg=StyleGuide.WHITE, relief="solid", bd=1)
        table_frame.pack(side="right", fill="both", expand=True)

        # Search
        search_frame = tk.Frame(table_frame, bg=StyleGuide.WHITE, padx=10, pady=10)
        search_frame.pack(fill="x")
        tk.Label(search_frame, text="Search:", bg=StyleGuide.WHITE).pack(side="left", padx=(0, 10))
        self.entry_search = tk.Entry(search_frame, **StyleGuide.get_entry_style())
        self.entry_search.pack(side="left", fill="x", expand=True, padx=(0, 10))
        tk.Button(search_frame, text="Search", command=self.search_books, **StyleGuide.get_button_style("primary")).pack(side="left")

        # Treeview
        columns = ("ID", "Title", "Author", "Price", "Stock")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def load_books(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        books = self.book_service.get_all_books()
        for book in books:
            self.tree.insert("", "end", values=(book.id, book.title, book.author, book.price, book.stock))

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            self.clear_form()
            self.book_id_var.set(values[0])
            self.entry_title.insert(0, values[1])
            self.entry_author.insert(0, values[2])
            self.entry_price.insert(0, values[3])
            self.entry_stock.insert(0, values[4])

    def clear_form(self):
        self.book_id_var.set("")
        self.entry_title.delete(0, tk.END)
        self.entry_author.delete(0, tk.END)
        self.entry_price.delete(0, tk.END)
        self.entry_stock.delete(0, tk.END)

    def add_book(self):
        title = self.entry_title.get()
        author = self.entry_author.get()
        try:
            price = float(self.entry_price.get())
            stock = int(self.entry_stock.get())
        except ValueError:
            messagebox.showerror("Error", "Price must be a number and Stock must be an integer.")
            return

        if title and author:
            if self.book_service.add_book(title, author, price, stock):
                messagebox.showinfo("Success", "Book added successfully")
                self.load_books()
                self.clear_form()
            else:
                messagebox.showerror("Error", "Failed to add book")
        else:
            messagebox.showerror("Error", "Title and Author are required")

    def update_book(self):
        book_id = self.book_id_var.get()
        if not book_id:
            messagebox.showerror("Error", "Please select a book to update")
            return

        title = self.entry_title.get()
        author = self.entry_author.get()
        try:
            price = float(self.entry_price.get())
            stock = int(self.entry_stock.get())
        except ValueError:
            messagebox.showerror("Error", "Price must be a number and Stock must be an integer.")
            return

        if self.book_service.update_book(book_id, title, author, price, stock):
            messagebox.showinfo("Success", "Book updated successfully")
            self.load_books()
            self.clear_form()
        else:
            messagebox.showerror("Error", "Failed to update book")

    def delete_book(self):
        book_id = self.book_id_var.get()
        if not book_id:
            messagebox.showerror("Error", "Please select a book to delete")
            return

        if messagebox.askyesno("Confirm", "Are you sure you want to delete this book?"):
            if self.book_service.delete_book(book_id):
                messagebox.showinfo("Success", "Book deleted successfully")
                self.load_books()
                self.clear_form()
            else:
                messagebox.showerror("Error", "Failed to delete book")

    def search_books(self):
        search_term = self.entry_search.get()
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        books = self.book_service.search_books(search_term)
        for book in books:
            self.tree.insert("", "end", values=(book.id, book.title, book.author, book.price, book.stock))

    def go_back(self):
        from app.views.dashboard import DashboardView
        self.controller.show_view(DashboardView)
