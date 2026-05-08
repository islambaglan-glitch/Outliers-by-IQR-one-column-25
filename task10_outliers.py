import numpy as np


class Task10Outliers:
    def __init__(self, values, Q1, Q3, IQR):
        self.values = values
        self.Q1 = Q1
        self.Q3 = Q3
        self.IQR = IQR

        self.mask = None

    def execute(self):
        lower = self.Q1 - 1.5 * self.IQR
        upper = self.Q3 + 1.5 * self.IQR

        self.mask = (self.values < lower) | (self.values > upper)

        return self.mask