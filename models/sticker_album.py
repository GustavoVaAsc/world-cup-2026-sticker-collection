from dataclasses import dataclass, field
from typing import List, Dict
from models.sticker import Sticker
import json
import os


@dataclass
class StickerAlbum:
    all_stickers: List[Sticker] = field(default_factory=list)
    owned_stickers: Dict[str, int] = field(default_factory=dict)

    def add_sticker(self, sticker: Sticker, quantity: int = 1):
        if sticker.code in self.owned_stickers:
            self.owned_stickers[sticker.code] += quantity
        else:
            self.owned_stickers[sticker.code] = quantity

    def remove_sticker(self, sticker_code: str, quantity: int = 1) -> bool:
        if sticker_code not in self.owned_stickers:
            return False
        if self.owned_stickers[sticker_code] < quantity:
            return False
        self.owned_stickers[sticker_code] -= quantity
        if self.owned_stickers[sticker_code] == 0:
            del self.owned_stickers[sticker_code]
        return True

    def get_missing_stickers(self) -> List[Sticker]:
        owned_codes = set(self.owned_stickers.keys())
        return [s for s in self.all_stickers if s.code not in owned_codes]

    def get_owned_stickers(self) -> Dict[str, int]:
        return self.owned_stickers.copy()

    def is_owned(self, sticker_code: str) -> bool:
        return sticker_code in self.owned_stickers

    def get_quantity(self, sticker_code: str) -> int:
        return self.owned_stickers.get(sticker_code, 0)