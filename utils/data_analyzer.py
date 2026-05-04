import pandas as pd
from typing import List, Dict, Tuple


class DataAnalyzer:
    def __init__(self, all_stickers_codes: List[str], owned_stickers: Dict[str, int]):
        self.all_stickers_codes = all_stickers_codes
        self.owned_stickers = owned_stickers
        self.df_all = pd.DataFrame({"code": all_stickers_codes})
        self.df_owned = pd.DataFrame(
            [{"code": code, "quantity": qty} for code, qty in owned_stickers.items()]
        )

    def get_missing_count(self) -> int:
        owned_codes = set(self.owned_stickers.keys())
        return sum(1 for code in self.all_stickers_codes if code not in owned_codes)

    def get_obtained_count(self) -> int:
        return len(self.owned_stickers)

    def get_missing_stickers_df(self) -> pd.DataFrame:
        owned_codes = set(self.owned_stickers.keys())
        missing = [code for code in self.all_stickers_codes if code not in owned_codes]
        return pd.DataFrame({"code": missing})

    def get_obtained_stickers_df(self) -> pd.DataFrame:
        return self.df_owned.copy()

    def get_statistics(self) -> Dict:
        total = len(self.all_stickers_codes)
        obtained = self.get_obtained_count()
        missing = self.get_missing_count()
        return {
            "total": total,
            "obtained": obtained,
            "missing": missing,
            "completion_percentage": round((obtained / total) * 100, 2) if total > 0 else 0
        }

    def get_histogram_data(self) -> Tuple[List[int], List[int]]:
        bins = [0, 1, 2, 3, 4, 5, 10, 20, 50, 100]
        counts = []
        for i in range(len(bins) - 1):
            count = sum(1 for qty in self.owned_stickers.values() if bins[i] <= qty < bins[i+1])
            counts.append(count)
        counts.append(sum(1 for qty in self.owned_stickers.values() if qty >= bins[-1]))
        return bins, counts