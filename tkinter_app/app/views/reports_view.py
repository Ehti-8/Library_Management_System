import tkinter as tk
from tkinter import ttk
from app.utils.style import StyleGuide
from app.services.billing_service import BillingService

class ReportsView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleGuide.BG_COLOR)
        self.controller = controller
        self.billing_service = BillingService()
        
        self.create_widgets()
        self.load_transactions()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self, bg=StyleGuide.WHITE, height=60)
        header_frame.pack(fill="x")
        
        tk.Label(header_frame, text="Transaction Reports", bg=StyleGuide.WHITE, font=StyleGuide.FONT_HEADER).pack(side="left", padx=20, pady=15)
        
        back_btn = tk.Button(header_frame, text="Back to Dashboard", command=self.go_back, **StyleGuide.get_button_style("secondary"))
        back_btn.pack(side="right", padx=20, pady=15)

        # Content Area
        content_frame = tk.Frame(self, bg=StyleGuide.BG_COLOR, padx=20, pady=20)
        content_frame.pack(fill="both", expand=True)

        # Search
        search_frame = tk.Frame(content_frame, bg=StyleGuide.BG_COLOR)
        search_frame.pack(fill="x", pady=(0, 10))
        
        tk.Label(search_frame, text="Search (Book/User):", bg=StyleGuide.BG_COLOR).pack(side="left", padx=(0, 10))
        self.entry_search = tk.Entry(search_frame, **StyleGuide.get_entry_style(), width=40)
        self.entry_search.pack(side="left", ipady=3)
        tk.Button(search_frame, text="Search", command=self.search_transactions, **StyleGuide.get_button_style("primary")).pack(side="left", padx=10)
        tk.Button(search_frame, text="Show All", command=self.load_transactions, **StyleGuide.get_button_style("secondary")).pack(side="left")

        # Table
        table_frame = tk.Frame(content_frame, bg=StyleGuide.WHITE, relief="solid", bd=1)
        table_frame.pack(fill="both", expand=True)

        columns = ("Transaction ID", "Book Title", "User", "Date", "Type")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
            
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def load_transactions(self):
        self.entry_search.delete(0, tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        transactions = self.billing_service.get_all_transactions()
        for t in transactions:
            self.tree.insert("", "end", values=(t['id'], t['book_title'], t['username'], t['transaction_date'], t['type'].upper()))

    def search_transactions(self):
        search_term = self.entry_search.get()
        if not search_term:
            self.load_transactions()
            return
            
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        transactions = self.billing_service.search_transactions(search_term)
        for t in transactions:
            self.tree.insert("", "end", values=(t['id'], t['book_title'], t['username'], t['transaction_date'], t['type'].upper()))

    def go_back(self):
        from app.views.dashboard import DashboardView
        self.controller.show_view(DashboardView)
