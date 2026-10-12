import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from landmark import *

class Park:
    def __init__(self, attractions, landmarks, rows=67, columns=67):
        self._rows = rows
        self._columns = columns
        self._attractions = attractions
        self._landmarks = landmarks

    def get_attractions(self):
        return self._attractions
    
    def get_landmarks(self):
        return self._landmarks

    def map(self):
        data = np.zeros((self._rows, self._columns), dtype=int)

        coords = self._attractions[0].flood_fill()
        for coord in coords:
            data[coord[0]][coord[1]] = 2

        fig, ax = plt.subplots(figsize=(14, 9))

        ax.imshow(
            data,
            cmap="RdYlBu_r",
            vmin=0,
            vmax=4,
            interpolation="nearest"
        )

        ax.grid(
            which="minor",
            color="white",
            linewidth=0.5
        )
        ax.axis("off")
        
        plt.close(fig)

        return fig
    