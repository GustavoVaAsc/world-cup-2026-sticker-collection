import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import tkinter as tk
import tempfile
import os
from typing import Dict


class StickerPlotter:
    @staticmethod
    def _create_plot_window(title: str, fig: Figure):
        window = tk.Toplevel()
        window.title(title)
        window.geometry("800x600")

        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
            tmp_path = tmp.name

        fig.savefig(tmp_path, format='png', dpi=100)
        plt.close(fig)

        photo = tk.PhotoImage(file=tmp_path)

        label = tk.Label(window, image=photo)
        label.image = photo
        label.pack(fill=tk.BOTH, expand=True)

        button_frame = tk.Frame(window)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X)
        tk.Button(button_frame, text="Close", command=lambda: (os.unlink(tmp_path) if os.path.exists(tmp_path) else None, window.destroy())).pack(pady=10)

        return window

    @staticmethod
    def plot_missing_vs_obtained_histogram(missing_count: int, obtained_count: int, total: int):
        fig, ax = plt.subplots(figsize=(10, 6))

        categories = ['Missing Stickers', 'Obtained Stickers']
        values = [missing_count, obtained_count]
        colors = ['#e74c3c', '#2ecc71']

        bars = ax.bar(categories, values, color=colors, edgecolor='black', linewidth=1.2)

        for bar, val in zip(bars, values):
            height = bar.get_height()
            ax.annotate(f'{val}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom',
                        fontsize=14, fontweight='bold')

        ax.set_xlabel('Sticker Status', fontsize=12)
        ax.set_ylabel('Number of Stickers', fontsize=12)
        ax.set_title('WC 2026 Sticker Album: Missing vs Obtained Stickers', fontsize=14, fontweight='bold')
        ax.set_ylim(0, max(values) * 1.15 if max(values) > 0 else 1)

        plt.tight_layout()
        StickerPlotter._create_plot_window("Missing vs Obtained Stickers", fig)

    @staticmethod
    def plot_quantity_distribution(owned_stickers: Dict[str, int]):
        fig, ax = plt.subplots(figsize=(10, 6))

        if not owned_stickers:
            ax.text(0.5, 0.5, 'No stickers owned yet', ha='center', va='center', fontsize=14)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            ax.set_title('Distribution of Sticker Quantities in Collection', fontsize=14, fontweight='bold')
        else:
            quantities = list(owned_stickers.values())
            ax.hist(quantities, bins=20, color='#3498db', edgecolor='black', alpha=0.7)
            ax.set_xlabel('Quantity of Each Sticker', fontsize=12)
            ax.set_ylabel('Number of Unique Stickers', fontsize=12)
            ax.set_title('Distribution of Sticker Quantities in Collection', fontsize=14, fontweight='bold')

        plt.tight_layout()
        StickerPlotter._create_plot_window("Sticker Quantity Distribution", fig)