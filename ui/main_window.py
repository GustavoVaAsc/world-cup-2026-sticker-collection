import tkinter as tk
from tkinter import ttk

from ui.theme import Theme, StyledLabel
from ui.sticker_management import StickerManagementFrame
from ui.sticker_list import StickerListFrame
from ui.visualization import VisualizationFrame


class StickerAlbumApp:
    def __init__(self, album, analyzer, db):
        self.album = album
        self.analyzer = analyzer
        self.db = db
        self.root = tk.Tk()
        self.root.title("WC 2026 Sticker Album")
        self.root.geometry("1600x900")
        self.root.configure(bg=Theme.BG_COLOR)
        self.root.resizable(False, False)
        self._create_widgets()

    def _create_widgets(self):
        header = tk.Frame(self.root, bg=Theme.PRIMARY_COLOR, height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="FIFA World Cup 2026 - Sticker Album",
            bg=Theme.PRIMARY_COLOR,
            fg=Theme.WHITE,
            font=Theme.get_header_font(18)
        )
        title.pack(pady=15)

        main_container = tk.Frame(self.root, bg=Theme.BG_COLOR)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        left_panel = tk.Frame(main_container, bg=Theme.BG_COLOR)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        right_panel = tk.Frame(main_container, bg=Theme.BG_COLOR)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))

        self.management_frame = StickerManagementFrame(left_panel, self.album, self._on_data_update)
        self.management_frame.pack(fill=tk.X, pady=(0, 15))

        self.list_frame = StickerListFrame(left_panel, self.album, self._on_data_update)
        self.list_frame.pack(fill=tk.BOTH, expand=True)

        self.viz_frame = VisualizationFrame(right_panel, self.album, self.analyzer, self._on_stats_update)
        self.viz_frame.pack(fill=tk.BOTH, expand=True)

    def _on_data_update(self):
        self.db.save_collection("owned_stickers", self.album.owned_stickers)
        self._on_stats_update()

    def _on_stats_update(self):
        self.analyzer = DataAnalyzer(
            all_stickers_codes=[s.code for s in self.album.all_stickers],
            owned_stickers=self.album.owned_stickers
        )
        self.viz_frame.analyzer = self.analyzer
        self.viz_frame.update_statistics()

    def run(self):
        self.root.mainloop()
