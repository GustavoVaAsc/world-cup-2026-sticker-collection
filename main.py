import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import Sticker, StickerAlbum
from utils import ExcelLoader, DataAnalyzer
from database import JSONDatabase
from ui import StickerAlbumApp


class StickerCollectionApp:
    def __init__(self):
        self.excel_file = "dataset/StickerAlbumWC2026.xlsm"
        self.json_file = "dataset/owned_stickers.json"
        self.db = JSONDatabase(self.json_file)
        self.album = StickerAlbum()
        self._load_data()

    def _load_data(self):
        loader = ExcelLoader(self.excel_file)
        self.album.all_stickers = loader.load_stickers_from_excel()

        owned_data = self.db.get_collection("owned_stickers")
        self.album.owned_stickers = {str(k): int(v) for k, v in owned_data.items()}

        self.analyzer = DataAnalyzer(
            all_stickers_codes=[s.code for s in self.album.all_stickers],
            owned_stickers=self.album.owned_stickers
        )

    def run(self):
        app = StickerAlbumApp(self.album, self.analyzer, self.db)
        app.run()


if __name__ == "__main__":
    app = StickerCollectionApp()
    app.run()