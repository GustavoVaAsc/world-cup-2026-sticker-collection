import tkinter as tk
from tkinter import messagebox, ttk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.sticker_album import StickerAlbum

from ui.theme import Theme, StyledButton, StyledEntry, StyledLabel
from models.sticker import normalize_code


class StickerManagementFrame(ttk.Frame):
    def __init__(self, parent, album: "StickerAlbum", on_update_callback):
        super().__init__(parent)
        self.album = album
        self.on_update_callback = on_update_callback
        self._create_widgets()

    def _create_widgets(self):
        title = StyledLabel(self, text="Sticker Management", font_size=16, bold=True, color=Theme.PRIMARY_COLOR)
        title.pack(pady=(0, 20))

        register_frame = ttk.LabelFrame(self, text="Register New Sticker", padding=15)
        register_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(register_frame, text="Sticker Code:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.code_entry = StyledEntry(register_frame, width=25)
        self.code_entry.grid(row=0, column=1, pady=5, padx=5)

        ttk.Label(register_frame, text="Quantity:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.qty_entry = StyledEntry(register_frame, width=25)
        self.qty_entry.insert(0, "1")
        self.qty_entry.grid(row=1, column=1, pady=5, padx=5)

        btn_frame = ttk.Frame(register_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        StyledButton(btn_frame, text="Register", command=self._register_sticker, bg_color=Theme.SUCCESS_COLOR).pack(side=tk.LEFT, padx=5)

        remove_frame = ttk.LabelFrame(self, text="Remove Sticker", padding=15)
        remove_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(remove_frame, text="Sticker Code:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.remove_code_entry = StyledEntry(remove_frame, width=25)
        self.remove_code_entry.grid(row=0, column=1, pady=5, padx=5)

        ttk.Label(remove_frame, text="Quantity:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.remove_qty_entry = StyledEntry(remove_frame, width=25)
        self.remove_qty_entry.insert(0, "1")
        self.remove_qty_entry.grid(row=1, column=1, pady=5, padx=5)

        btn_frame2 = ttk.Frame(remove_frame)
        btn_frame2.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        StyledButton(btn_frame2, text="Remove", command=self._remove_sticker, bg_color=Theme.ACCENT_COLOR).pack(side=tk.LEFT, padx=5)

    def _register_sticker(self):
        raw_code = self.code_entry.get().strip()
        qty_text = self.qty_entry.get().strip()

        if not raw_code:
            messagebox.showerror("Error", "Please enter a sticker code.")
            return

        try:
            qty = int(qty_text) if qty_text else 1
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a number.")
            return

        code = raw_code.upper()
        sticker = None
        for s in self.album.all_stickers:
            if s.normalized_code == normalize_code(code):
                sticker = s
                break

        if sticker is None:
            messagebox.showerror("Error", f"Sticker '{code}' does not exist in the album.")
            return

        self.album.add_sticker(sticker, qty)
        self.on_update_callback()
        self.code_entry.delete(0, tk.END)
        self.qty_entry.delete(0, tk.END)
        self.qty_entry.insert(0, "1")
        messagebox.showinfo("Success", f"Registered {qty}x sticker '{code}'.")

    def _remove_sticker(self):
        raw_code = self.remove_code_entry.get().strip()
        qty_text = self.remove_qty_entry.get().strip()

        if not raw_code:
            messagebox.showerror("Error", "Please enter a sticker code.")
            return

        try:
            qty = int(qty_text) if qty_text else 1
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a number.")
            return

        code = raw_code.upper()
        normalized = normalize_code(code)
        actual_code = None
        for s in self.album.all_stickers:
            if s.normalized_code == normalized:
                actual_code = s.code
                break

        if actual_code is None:
            messagebox.showerror("Error", f"Sticker '{code}' does not exist in the album.")
            return

        if self.album.remove_sticker(actual_code, qty):
            self.on_update_callback()
            self.remove_code_entry.delete(0, tk.END)
            self.remove_qty_entry.delete(0, tk.END)
            self.remove_qty_entry.insert(0, "1")
            messagebox.showinfo("Success", f"Removed {qty}x sticker '{code}'.")
        else:
            messagebox.showerror("Error", f"Cannot remove sticker '{code}'. Check code and quantity.")