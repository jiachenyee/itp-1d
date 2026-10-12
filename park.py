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

    def get_all_coordinates(self, regions):
        region_coordinates = []
        for region in regions:
            region_coordinates += region.fill()

        return region_coordinates

    def map(self):
        data = np.zeros((self._rows, self._columns), dtype=int)

        coords = self.get_all_coordinates(self._attractions)

        for coord in coords:
            # NUMPY ARRAYS ARE (y, x) NOT (x, y) 
            data[coord[1]][coord[0]] = 1

        fig, ax = plt.subplots(figsize=(10, 10))

        ax.imshow(
            data,
            cmap="RdYlBu_r",
            vmin=0,
            vmax=4,
            interpolation="nearest",
            origin="lower"
        )

        ax.grid(
            which="minor",
            color="white",
            linewidth=0.5
        )
        ax.axis("off")
        
        plt.close(fig)

        return fig
    