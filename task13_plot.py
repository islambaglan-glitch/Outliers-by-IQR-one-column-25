import matplotlib.pyplot as plt
import numpy as np


class Task13Plot:
    def __init__(self, df, mask):
        self.df = df
        self.mask = mask

    def execute(self):
        values = self.df.iloc[:, 0].to_numpy()
        colors = np.where(self.mask, "red", "blue")

        plt.figure(figsize=(8, 5))
        plt.scatter(self.df.index, values, c=colors)

        plt.title("IQR Outliers")
        plt.xlabel("Index")
        plt.ylabel("Value")

        path = "outliers.png"
        plt.savefig(path)
        plt.close()

        return path
