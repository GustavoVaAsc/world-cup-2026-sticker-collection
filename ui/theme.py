import tkinter as tk
from tkinter import font as tkfont


class Theme:
    PRIMARY_COLOR = "#1a5276"
    SECONDARY_COLOR = "#2980b9"
    ACCENT_COLOR = "#e74c3c"
    BG_COLOR = "#ecf0f1"
    TEXT_COLOR = "#2c3e50"
    WHITE = "#ffffff"
    SUCCESS_COLOR = "#27ae60"
    WARNING_COLOR = "#f39c12"
    FONT_FAMILY = "Helvetica"

    @classmethod
    def get_header_font(cls, size=14):
        return tkfont.Font(family=cls.FONT_FAMILY, size=size, weight="bold")

    @classmethod
    def get_normal_font(cls, size=11):
        return tkfont.Font(family=cls.FONT_FAMILY, size=size)

    @classmethod
    def get_small_font(cls, size=9):
        return tkfont.Font(family=cls.FONT_FAMILY, size=size)


class StyledButton(tk.Button):
    def __init__(self, parent, text, command, bg_color=None, fg_color=None, **kwargs):
        default_bg = Theme.PRIMARY_COLOR if bg_color is None else bg_color
        default_fg = Theme.WHITE if fg_color is None else fg_color
        super().__init__(
            parent,
            text=text,
            command=command,
            bg=default_bg,
            fg=default_fg,
            activebackground=Theme.SECONDARY_COLOR,
            activeforeground=default_fg,
            font=Theme.get_normal_font(),
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2",
            **kwargs
        )
        self.bind("<Enter>", lambda e: self.configure(bg=Theme.SECONDARY_COLOR))
        self.bind("<Leave>", lambda e: self.configure(bg=default_bg))

    def configure(self, **kwargs):
        if 'bg' in kwargs and kwargs['bg'] == Theme.SECONDARY_COLOR:
            super().configure(bg=Theme.SECONDARY_COLOR)
        else:
            super().configure(**kwargs)


class StyledEntry(tk.Entry):
    def __init__(self, parent, **kwargs):
        super().__init__(
            parent,
            font=Theme.get_normal_font(),
            bg=Theme.WHITE,
            fg=Theme.TEXT_COLOR,
            relief=tk.SOLID,
            borderwidth=1,
            **kwargs
        )


class StyledLabel(tk.Label):
    def __init__(self, parent, text="", font_size=11, bold=False, color=None, **kwargs):
        font = Theme.get_header_font(font_size) if bold else Theme.get_normal_font(font_size)
        fg = color if color else Theme.TEXT_COLOR
        super().__init__(
            parent,
            text=text,
            font=font,
            fg=fg,
            bg=Theme.BG_COLOR,
            **kwargs
        )