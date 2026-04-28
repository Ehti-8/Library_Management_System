import tkinter as tk
from tkinter import messagebox
from app.utils.style import StyleGuide
from app.services.auth import AuthService

class LoginView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=StyleGuide.BG_COLOR)
        self.controller = controller
        self.auth_service = AuthService()
        
        self.create_widgets()

    def create_widgets(self):
        # Center frame
        center_frame = tk.Frame(self, bg=StyleGuide.BG_COLOR)
        center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Title
        title_label = tk.Label(center_frame, text="Library Management System", **StyleGuide.get_label_style("title"))
        title_label.pack(pady=(0, 30))

        # Login Box
        box_frame = tk.Frame(center_frame, bg=StyleGuide.WHITE, padx=40, pady=40, relief="solid", bd=1)
        box_frame.pack()

        # Username
        tk.Label(box_frame, text="Username", bg=StyleGuide.WHITE, fg=StyleGuide.FG_COLOR, font=StyleGuide.FONT_BODY).pack(anchor="w")
        self.username_entry = tk.Entry(box_frame, **StyleGuide.get_entry_style(), width=30)
        self.username_entry.pack(pady=(5, 15), ipady=5)

        # Password
        tk.Label(box_frame, text="Password", bg=StyleGuide.WHITE, fg=StyleGuide.FG_COLOR, font=StyleGuide.FONT_BODY).pack(anchor="w")
        self.password_entry = tk.Entry(box_frame, **StyleGuide.get_entry_style(), width=30, show="*")
        self.password_entry.pack(pady=(5, 25), ipady=5)

        # Login Button
        login_btn = tk.Button(box_frame, text="Login", command=self.handle_login, **StyleGuide.get_button_style("primary"))
        login_btn.pack(fill="x")
        
        # Bind enter key to login
        self.controller.bind('<Return>', lambda event: self.handle_login())

    def handle_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        user = self.auth_service.login(username, password)
        if user:
            # Import here to avoid circular imports if any
            from app.views.dashboard import DashboardView
            self.controller.unbind('<Return>') # Unbind enter key
            self.controller.current_user = user
            self.controller.show_view(DashboardView)
        else:
            messagebox.showerror("Error", "Invalid credentials")
