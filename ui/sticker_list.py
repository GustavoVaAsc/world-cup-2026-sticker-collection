import tkinter as tk
from tkinter import ttk, messagebox
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.sticker_album import StickerAlbum

from ui.theme import Theme, StyledButton, StyledLabel


class StickerListFrame(ttk.Frame):
    def __init__(self, parent, album: "StickerAlbum", on_update_callback):
        super().__init__(parent)
        self.album = album
        self.on_update_callback = on_update_callback
        self._create_widgets()

    def _create_widgets(self):
        title = StyledLabel(self, text="Sticker Lists", font_size=16, bold=True, color=Theme.PRIMARY_COLOR)
        title.pack(pady=(0, 15))

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=(0, 15))
        StyledButton(btn_frame, text="View Missing Stickers", command=self._show_missing, bg_color=Theme.WARNING_COLOR).pack(side=tk.LEFT, padx=5)
        StyledButton(btn_frame, text="View Owned Stickers", command=self._show_owned, bg_color=Theme.SUCCESS_COLOR).pack(side=tk.LEFT, padx=5)

    def _show_missing(self):
        missing = self.album.get_missing_stickers()

        popup = tk.Toplevel(self)
        popup.title("Missing Stickers")
        popup.geometry("600x400")

        label = StyledLabel(popup, text=f"Missing Stickers ({len(missing)} total)", font_size=14, bold=True)
        label.pack(pady=10)

        scroll_y = ttk.Scrollbar(popup, orient=tk.VERTICAL)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        listbox = tk.Listbox(popup, yscrollcommand=scroll_y.set, font=Theme.get_small_font())
        listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        scroll_y.config(command=listbox.yview)

        for sticker in sorted(missing, key=lambda s: (s.team, s.number)):
            listbox.insert(tk.END, f"{sticker.code} - {sticker.team} (#{sticker.number})")

    def _show_owned(self):
        owned = self.album.get_owned_stickers()

        popup = tk.Toplevel(self)
        popup.title("Owned Stickers")
        popup.geometry("600x400")

        label = StyledLabel(popup, text=f"Owned Stickers ({len(owned)} unique, {sum(owned.values())} total)", font_size=14, bold=True)
        label.pack(pady=10)

        scroll_y = ttk.Scrollbar(popup, orient=tk.VERTICAL)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        listbox = tk.Listbox(popup, yscrollcommand=scroll_y.set, font=Theme.get_small_font())
        listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        scroll_y.config(command=listbox.yview)

        owned_list = []
        for code, qty in owned.items():
            for s in self.album.all_stickers:
                if s.code == code:
                    owned_list.append((s.team, s.code, s.number, qty))
                    break
        for team, code, number, qty in sorted(owned_list):
            listbox.insert(tk.END, f"{code} - {team} (#{number}) - Qty: {qty}")