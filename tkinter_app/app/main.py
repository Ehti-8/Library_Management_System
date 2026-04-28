import tkinter as tk
from app.views.login import LoginView
from app.utils.style import StyleGuide
from app.utils.db import initialize_db

class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("1000x600")
        self.minsize(800, 500)
        
        # Initialize the database on startup
        initialize_db()
        
        StyleGuide.apply_window_style(self)
        
        # Center the window
        self.center_window()
        
        # Container to hold all frames
        self.container = tk.Frame(self, bg=StyleGuide.BG_COLOR)
        self.container.pack(fill="both", expand=True)
        
        # Dictionary to keep track of frames
        self.frames = {}
        
        # Show login view initially
        self.show_view(LoginView)

    def center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def show_view(self, ViewClass, *args, **kwargs):
        """Destroy current views and show the requested one."""
        for widget in self.container.winfo_children():
            widget.destroy()
            
        view = ViewClass(self.container, self, *args, **kwargs)
        view.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()
