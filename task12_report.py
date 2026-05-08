import numpy as np


class Task12Report:
    def __init__(self, mask):
        self.mask = mask

    def execute(self):
        indices = np.where(self.mask)[0]

        count = len(indices)
        sample = indices[:20].tolist()

        return count, sample