from dataclasses import dataclass
from typing import Optional
import unicodedata


def normalize_code(code: str) -> str:
    return unicodedata.normalize('NFKD', code).encode('ASCII', 'ignore').decode('ASCII').upper()


@dataclass
class Sticker:
    code: str
    team: str
    number: int

    @property
    def normalized_code(self) -> str:
        return normalize_code(self.code)

    def to_dict(self):
        return {"code": self.code, "team": self.team, "number": self.number}

    @staticmethod
    def from_dict(data):
        return Sticker(
            code=data["code"],
            team=data["team"],
            number=data["number"]
        )