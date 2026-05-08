import pandas as pd
import numpy as np


class Task9Quartiles:
    def __init__(self, file_name):
        self.file_name = file_name
        self.values = None
        self.Q1 = None
        self.Q3 = None
        self.IQR = None

    def execute(self):
        df = pd.read_csv(self.file_name)
        self.values = df.iloc[:, 0].to_numpy()

        self.Q1 = np.percentile(self.values, 25)
        self.Q3 = np.percentile(self.values, 75)
        self.IQR = self.Q3 - self.Q1

        return self.values, self.Q1, self.Q3, self.IQR