import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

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
    """
    retrieves all the coordinates for both attractions and landmarks
    """
    def get_all_coordinates(self):
        return self.get_all_coordinates(self._attractions) + self.get_all_coordinates(self._landmarks)

    """
    retrieves all the coordinates for either attractions or landmarks
    """
    def get_all_coordinates(self, regions):
        region_coordinates = []

        # Loop through each region in the list of regions and fill the coordinates of the region
        for region in regions:
            region_coordinates += region.fill()

        return region_coordinates

    """
    returns a numpy 2d array of the park's layout
    [
        [0, 1, 2, 0]
        [1, 1, 2, 2]
        [0, 1, 0, 2]
        [0, 0, 0, 0]
    ]
    
    0 -> pathways
    1 -> attractions
    2 -> landmarks
    3 -> entry points
    """
    def get_map_array(self):
        # 1. create a 2d array of zeros the size of the park (rows and columns)
        data = np.zeros((self._rows, self._columns), dtype=int)

        # 2. for all the attractions, set the value at its coordinates to 1
        for coord in self.get_all_coordinates(self._attractions):
            data[coord[1]][coord[0]] = 1

        # 3. repeat for landmarks
        for coord in self.get_all_coordinates(self._landmarks):
            data[coord[1]][coord[0]] = 2

        # 4. get entry points for attractions
        for attraction in self._attractions:
            point = attraction.get_entry_point()
            data[point[1]][point[0]] = 3

        # 5. return it back!
        return data

    """
    displays a map of the Park object using matplotlib
    """
    def get_map(self):
        # 1. define colors
        colors = [
            "#F3EEB5", # walkways
            "#8BC053", # attractions
            "#3E62E5", # landmarks
            "#0C411A", # entry points
            "#000000", # placeholders bc im lazy
        ]

        # 3. define the boundaries -- this just helps with the color rendering
        boundary_norm = BoundaryNorm(
            boundaries=[-0.5, 0.5, 1.5, 2.5, 3.5, 4.5],
            ncolors=len(colors)
        )

        # 4. fetch the data
        data = self.get_map_array()

        # 5. create a plot where each cell's size is 10x10
        fig, ax = plt.subplots(figsize=(10, 10))

        # 6. make the graph with the data, color map, boundary, and origin set to bottom left
        ax.imshow(
            data,
            cmap=ListedColormap(colors),
            norm=boundary_norm,
            interpolation="nearest",
            origin="lower"
        )

        # 7. remove the axis / annotations there so it looks like a cohesive map
        ax.axis("off")

        # 8. close it and return it!
        plt.close(fig)

        return fig
    