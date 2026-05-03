import pandas as pd
import numpy as np


class IQRDetector:
    def __init__(self, file_name):
        self.file_name = file_name
        self.values = None
        self.Q1 = None
        self.Q3 = None

    def load_data(self):
        df = pd.read_csv(self.file_name)
        self.values = df.iloc[:, 0].to_numpy()

    def calculate_quartiles(self):
        self.Q1 = np.percentile(self.values, 25)
        self.Q3 = np.percentile(self.values, 75)

    def show_result(self):
        print("Q1 =", self.Q1)
        print("Q3 =", self.Q3)


detector = IQRDetector("values.csv")

detector.load_data()
detector.calculate_quartiles()
detector.show_result()