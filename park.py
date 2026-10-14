import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

import numpy as np

from typing import Literal

from attraction import *
from landmark import *

Direction = Literal["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"]

# Create object Park, taking a list of Attraction and Landmark objects as parameters
class Park:

    # Initialize the Park object with a list of Attraction and Landmark objects, and optional rows and columns
    def __init__(self, attractions: list[Attraction], landmarks: list[Landmark], rows:int=67, columns:int=67):
        self._rows = rows
        self._columns = columns
        self._attractions = attractions
        self._landmarks = landmarks
        self._user_position = (rows, (columns // 2))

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
    100-200 -> attractions
    2 -> landmarks
    3 -> entry points
    """
    def get_map_array(self):
        # 1. create a 2d array of zeros the size of the park (rows and columns)
        data = np.zeros((self._rows, self._columns), dtype=int)

        # 2. for all the attractions, set the value at its coordinates to 1
        for (index, attraction) in enumerate(self._attractions):
            attraction_coordinates = attraction.fill()
            for coord in attraction_coordinates:
                data[coord[1]][coord[0]] = 100 + index

        # 3. repeat for landmarks
        for coord in self.get_all_coordinates(self._landmarks):
            data[coord[1]][coord[0]] = 1

        # 4. get entry points for attractions
        for attraction in self._attractions:
            point = attraction.get_entry_point()
            data[point[1]][point[0]] = 3

        # 5. return it back!
        return data

    def generate_colors(self):
        walkways = "#C7E9B0"
        landmarks = "#3E62E5"
        black = "#000000"
        attractions = list(map(lambda x: x.get_color(), self._attractions))
        all_colors = [walkways, landmarks, black] + attractions

        boundaries = [-0.5, 0.5, 1.5] + [99.5 + i for i in range(len(attractions) + 1)]

        return (all_colors, boundaries)

    """
    displays a map of the Park object using matplotlib
    """
    def get_map(self):
        # 1. define colors
        colors, boundary = self.generate_colors()

        # 3. define the boundaries -- this just helps with the color rendering
        boundary_norm = BoundaryNorm(
            boundaries=boundary,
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

        return fig

    
    def get_user_position(self):
        """
        Get the current user's position

        Returns:
            tuple[int, int]: (x, y) coordinates of user's position
        """
        return self._user_position

    def user_step(self, direction: Direction, steps: int = 1):
        """
        Get the current user's position
    
        Args:
            direction (Direction): Direction to move.
            steps (int): Number of steps to take in the direction.
        """
        translation = (0, 0)
        match direction:
            case "north":
                translation = (0, 1)
            case "south":
                translation = (0, -1)
            case "east":
                translation = (1, 0)
            case "west":
                translation = (-1, 0)
            case _:
                raise ValueError("Unhandled direction")

        user_x, user_y = self._user_position
        translation_x, translation_y = translation
        
        self._user_position = (user_x + translation_x, user_y + translation_y)
    