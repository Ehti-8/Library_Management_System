# Modern UI Styling Configuration

class StyleGuide:
    # Colors
    BG_COLOR = "#f4f6f9"
    FG_COLOR = "#333333"
    PRIMARY = "#007bff"
    PRIMARY_HOVER = "#0056b3"
    SECONDARY = "#6c757d"
    SUCCESS = "#28a745"
    DANGER = "#dc3545"
    WHITE = "#ffffff"
    BORDER_COLOR = "#dee2e6"

    # Fonts
    FONT_TITLE = ("Helvetica", 24, "bold")
    FONT_HEADER = ("Helvetica", 16, "bold")
    FONT_BODY = ("Helvetica", 12)
    FONT_BUTTON = ("Helvetica", 12, "bold")

    @classmethod
    def apply_window_style(cls, window):
        window.configure(bg=cls.BG_COLOR)

    @classmethod
    def get_button_style(cls, btn_type="primary"):
        styles = {
            "primary": {"bg": cls.PRIMARY, "fg": cls.WHITE, "activebackground": cls.PRIMARY_HOVER},
            "secondary": {"bg": cls.SECONDARY, "fg": cls.WHITE, "activebackground": "#5a6268"},
            "danger": {"bg": cls.DANGER, "fg": cls.WHITE, "activebackground": "#c82333"}
        }
        style = styles.get(btn_type, styles["primary"])
        return {
            "font": cls.FONT_BUTTON,
            "bg": style["bg"],
            "fg": style["fg"],
            "activebackground": style["activebackground"],
            "activeforeground": cls.WHITE,
            "relief": "flat",
            "padx": 15,
            "pady": 8,
            "cursor": "hand2",
            "bd": 0
        }

    @classmethod
    def get_entry_style(cls):
        return {
            "font": cls.FONT_BODY,
            "bg": cls.WHITE,
            "fg": cls.FG_COLOR,
            "relief": "solid",
            "bd": 1,
            "insertbackground": cls.FG_COLOR,
            "highlightthickness": 1,
            "highlightbackground": cls.BORDER_COLOR,
            "highlightcolor": cls.PRIMARY
        }

    @classmethod
    def get_label_style(cls, type="body"):
        if type == "title":
            return {"font": cls.FONT_TITLE, "bg": cls.BG_COLOR, "fg": cls.FG_COLOR}
        elif type == "header":
            return {"font": cls.FONT_HEADER, "bg": cls.BG_COLOR, "fg": cls.FG_COLOR}
        return {"font": cls.FONT_BODY, "bg": cls.BG_COLOR, "fg": cls.FG_COLOR}
