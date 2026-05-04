import tkinter as tk
from tkinter import ttk
from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:
    from models.sticker_album import StickerAlbum
    from utils.data_analyzer import DataAnalyzer

from ui.theme import Theme, StyledButton, StyledLabel
from utils.plotter import StickerPlotter


class VisualizationFrame(ttk.Frame):
    def __init__(self, parent, album: "StickerAlbum", analyzer: "DataAnalyzer", on_stats_update_callback: Callable = None):
        super().__init__(parent)
        self.album = album
        self.analyzer = analyzer
        self.on_stats_update_callback = on_stats_update_callback
        self._create_widgets()

    def _create_widgets(self):
        title = StyledLabel(self, text="Visualizations", font_size=16, bold=True, color=Theme.PRIMARY_COLOR)
        title.pack(pady=(0, 20))

        stats_frame = ttk.LabelFrame(self, text="Collection Statistics", padding=15)
        stats_frame.pack(fill=tk.X, pady=(0, 20))

        stats = self.analyzer.get_statistics()
        self.total_label = StyledLabel(stats_frame, text=f"Total Stickers in Album: {stats['total']}")
        self.total_label.pack(anchor=tk.W)
        self.obtained_label = StyledLabel(stats_frame, text=f"Obtained Stickers: {stats['obtained']}")
        self.obtained_label.pack(anchor=tk.W)
        self.missing_label = StyledLabel(stats_frame, text=f"Missing Stickers: {stats['missing']}")
        self.missing_label.pack(anchor=tk.W)
        self.completion_label = StyledLabel(stats_frame, text=f"Completion: {stats['completion_percentage']}%")
        self.completion_label.pack(anchor=tk.W)

        plot_frame = ttk.LabelFrame(self, text="Charts", padding=15)
        plot_frame.pack(fill=tk.BOTH, expand=True)

        StyledButton(plot_frame, text="Missing vs Obtained Histogram", command=self._plot_missing_vs_obtained).pack(pady=10, fill=tk.X)
        StyledButton(plot_frame, text="Sticker Quantity Distribution", command=self._plot_quantity_distribution).pack(pady=10, fill=tk.X)

    def update_statistics(self):
        stats = self.analyzer.get_statistics()
        self.total_label.configure(text=f"Total Stickers in Album: {stats['total']}")
        self.obtained_label.configure(text=f"Obtained Stickers: {stats['obtained']}")
        self.missing_label.configure(text=f"Missing Stickers: {stats['missing']}")
        self.completion_label.configure(text=f"Completion: {stats['completion_percentage']}%")

    def _plot_missing_vs_obtained(self):
        stats = self.analyzer.get_statistics()
        StickerPlotter.plot_missing_vs_obtained_histogram(
            missing_count=stats['missing'],
            obtained_count=stats['obtained'],
            total=stats['total']
        )

    def _plot_quantity_distribution(self):
        StickerPlotter.plot_quantity_distribution(self.album.get_owned_stickers())