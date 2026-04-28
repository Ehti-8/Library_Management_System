import tkinter as tk
from tkinter import messagebox
from app.utils.style import StyleGuide
from app.services.billing_service import BillingService

class BillingView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleGuide.BG_COLOR)
        self.controller = controller
        self.billing_service = BillingService()
        
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self, bg=StyleGuide.WHITE, height=60)
        header_frame.pack(fill="x")
        
        tk.Label(header_frame, text="Billing & Transactions", bg=StyleGuide.WHITE, font=StyleGuide.FONT_HEADER).pack(side="left", padx=20, pady=15)
        
        back_btn = tk.Button(header_frame, text="Back to Dashboard", command=self.go_back, **StyleGuide.get_button_style("secondary"))
        back_btn.pack(side="right", padx=20, pady=15)

        # Content Area - Center Box
        content_frame = tk.Frame(self, bg=StyleGuide.BG_COLOR)
        content_frame.pack(fill="both", expand=True)

        center_box = tk.Frame(content_frame, bg=StyleGuide.WHITE, relief="solid", bd=1, padx=40, pady=40)
        center_box.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(center_box, text="Issue / Return Book", bg=StyleGuide.WHITE, font=StyleGuide.FONT_HEADER).pack(pady=(0, 20))

        # Book ID
        tk.Label(center_box, text="Book ID", bg=StyleGuide.WHITE, font=StyleGuide.FONT_BODY).pack(anchor="w")
        self.entry_book_id = tk.Entry(center_box, **StyleGuide.get_entry_style(), width=30)
        self.entry_book_id.pack(pady=(5, 15), ipady=5)

        # Buttons
        btn_frame = tk.Frame(center_box, bg=StyleGuide.WHITE)
        btn_frame.pack(fill="x", pady=10)
        
        tk.Button(btn_frame, text="Issue Book", command=self.issue_book, **StyleGuide.get_button_style("primary")).pack(side="left", expand=True, padx=5)
        tk.Button(btn_frame, text="Return Book", command=self.return_book, **StyleGuide.get_button_style("success")).pack(side="right", expand=True, padx=5)

    def get_current_user_id(self):
        return self.controller.current_user.id

    def issue_book(self):
        try:
            book_id = int(self.entry_book_id.get())
        except ValueError:
            messagebox.showerror("Error", "Book ID must be a number.")
            return

        success, msg = self.billing_service.issue_book(book_id, self.get_current_user_id())
        if success:
            messagebox.showinfo("Success", msg)
            self.entry_book_id.delete(0, tk.END)
        else:
            messagebox.showerror("Error", msg)

    def return_book(self):
        try:
            book_id = int(self.entry_book_id.get())
        except ValueError:
            messagebox.showerror("Error", "Book ID must be a number.")
            return

        success, msg = self.billing_service.return_book(book_id, self.get_current_user_id())
        if success:
            messagebox.showinfo("Success", msg)
            self.entry_book_id.delete(0, tk.END)
        else:
            messagebox.showerror("Error", msg)

    def go_back(self):
        from app.views.dashboard import DashboardView
        self.controller.show_view(DashboardView)
