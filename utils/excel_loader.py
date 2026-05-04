import pandas as pd
import os
from typing import List
from models.sticker import Sticker


class ExcelLoader:
    STICKER_CODES_ROW = 3
    STICKER_TEAMS_START_ROW = 4
    TEAM_NAME_COL = 0

    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_stickers_from_excel(self) -> List[Sticker]:
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File not found: {self.file_path}")

        df = pd.read_excel(self.file_path, sheet_name=0, header=None)
        return self._parse_stickers(df)

    def _parse_stickers(self, df: pd.DataFrame) -> List[Sticker]:
        stickers = []
        num_sticker_cols = 20
        num_teams_per_row = 8

        teams = []
        for row in range(self.STICKER_TEAMS_START_ROW, self.STICKER_TEAMS_START_ROW + 48):
            for col in range(num_teams_per_row):
                if row < len(df) and col < len(df.columns):
                    team = df.iloc[row, col]
                    if pd.notna(team) and isinstance(team, str) and not team.strip().startswith('Grupo'):
                        team_clean = team.strip()
                        if len(team_clean) > 1:
                            teams.append(team_clean)

        unique_teams = list(dict.fromkeys(teams))

        for col in range(8, 8 + num_sticker_cols):
            sticker_num = int(df.iloc[self.STICKER_CODES_ROW, col])
            for team in unique_teams:
                code = f"{team[:3].upper()}{sticker_num}"
                stickers.append(Sticker(code=code, team=team, number=sticker_num))
        return stickers