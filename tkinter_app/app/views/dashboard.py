import tkinter as tk
from tkinter import messagebox
from app.utils.style import StyleGuide

class DashboardView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleGuide.BG_COLOR)
        self.controller = controller
        
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self, bg=StyleGuide.PRIMARY, height=80)
        header_frame.pack(fill="x")
        
        user_name = getattr(self.controller, 'current_user', None)
        username_text = user_name.username if user_name else "User"

        title_label = tk.Label(header_frame, text=f"Welcome, {username_text}!", bg=StyleGuide.PRIMARY, fg=StyleGuide.WHITE, font=StyleGuide.FONT_TITLE)
        title_label.pack(side="left", padx=20, pady=20)
        
        logout_btn = tk.Button(header_frame, text="Logout", command=self.logout, **StyleGuide.get_button_style("danger"))
        logout_btn.pack(side="right", padx=20, pady=20)

        # Content Area - Grid for dashboard modules
        content_frame = tk.Frame(self, bg=StyleGuide.BG_COLOR)
        content_frame.pack(fill="both", expand=True, padx=40, pady=40)
        
        # Modules
        self.create_module_card(content_frame, "Manage Books", "Add, update, or remove books", self.open_books_view, 0, 0)
        self.create_module_card(content_frame, "Billing & Transactions", "Issue or return books", self.open_billing_view, 0, 1)
        self.create_module_card(content_frame, "Reports", "View all transactions", self.open_reports_view, 1, 0)

        # Configure grid weights
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)

    def create_module_card(self, parent, title, desc, command, row, col):
        card = tk.Frame(parent, bg=StyleGuide.WHITE, relief="solid", bd=1, padx=20, pady=20)
        card.grid(row=row, column=col, padx=20, pady=20, sticky="nsew")
        
        tk.Label(card, text=title, bg=StyleGuide.WHITE, fg=StyleGuide.PRIMARY, font=StyleGuide.FONT_HEADER).pack(pady=(0, 10))
        tk.Label(card, text=desc, bg=StyleGuide.WHITE, fg=StyleGuide.SECONDARY, font=StyleGuide.FONT_BODY).pack(pady=(0, 20))
        tk.Button(card, text="Open", command=command, **StyleGuide.get_button_style("primary")).pack()

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            from app.views.login import LoginView
            self.controller.current_user = None
            self.controller.show_view(LoginView)

    def open_books_view(self):
        from app.views.books_view import BooksView
        self.controller.show_view(BooksView)

    def open_billing_view(self):
        from app.views.billing import BillingView
        self.controller.show_view(BillingView)

    def open_reports_view(self):
        from app.views.reports_view import ReportsView
        self.controller.show_view(ReportsView)
