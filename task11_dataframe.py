import pandas as pd


class Task11DataFrame:
    def __init__(self, df, mask):
        self.df = df
        self.mask = mask

    def execute(self):
        self.df["is_outlier"] = self.mask
        return self.df