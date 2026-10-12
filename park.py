import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from landmark import *

# Create object Park, taking a list of Attraction and Landmark objects as parameters
class Park:

    # Initialize the Park object with a list of Attraction and Landmark objects, and optional rows and columns
    def __init__(self, attractions, landmarks, rows=67, columns=67):
        self._rows = rows
        self._columns = columns
        self._attractions = attractions
        self._landmarks = landmarks

    # Getters for the list of Attraction objects
    def get_attractions(self):
        return self._attractions
    
    # Getters for the list of Landmark objects
    def get_landmarks(self):
        return self._landmarks

    # Getters for all coordinates of the Attraction and Landmark objects in the Park object
    def get_all_coordinates(self, regions):
        region_coordinates = []

        # Loop through each region in the list of regions and fill the coordinates of the region
        for region in regions:
            region_coordinates += region.fill()

        return region_coordinates

    # Displays a map of the Park object using matplotlib
    def map(self):
        # Create a numpy array of zeros with the shape of the Park object
        data = np.zeros((self._rows, self._columns), dtype=int)

        # Get all coordinates of the Attraction objects in the Park object and fill the numpy array with 1s at those coordinates
        coords = self.get_all_coordinates(self._attractions)

        for coord in coords:
            # NUMPY ARRAYS ARE (y, x) NOT (x, y) 
            data[coord[1]][coord[0]] = 1
        
        fig, ax = plt.subplots(figsize=(10, 10))

        #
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
    