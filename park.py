import streamlit as st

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
        self._static_map = None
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
        return self.get_all_coordinates_for_region(self._attractions) + self.get_all_coordinates_for_region(self._landmarks)

    """
    retrieves all the coordinates for either attractions or landmarks
    """
    def get_all_coordinates_for_region(self, regions):
        region_coordinates = []

        # Loop through each region in the list of regions and fill the coordinates of the region
        for region in regions:
            region_coordinates += region.fill()

        return region_coordinates

    """
    returns a numpy 2d array of the park's layout
    [
        [0, 1, 2,  0]
        [1, 1, 2,  2]
        [0, 1, 0,  2]
        [0, 0, -1, 0]
    ]
    
    -1 -> user location
    0 -> field
    100-200 -> attractions
    200-300 -> attraction borders
    2 -> pathways
    3 -> selected_pathways 
    """
    def get_map_array(self):
        # 1. get the static version of the map - these are elements that wont change as the park progresses
        data = self._get_static_map()

        # 2. place the user!
        (user_x, user_y) = self.get_user_position()
        data[user_x][user_y] = -1

        # 3. return it back!
        return data

    def _get_static_map(self):
        # 1. if the map exists in the cache, use it.
        if self._static_map is not None:
            return self._static_map
        
        # 2. create a 2d array of zeros the size of the park (rows and columns)
        data = np.zeros((self._rows, self._columns), dtype=int)
    
        # 3. for all the attractions, set the value at its coordinates to their number
        for (index, attraction) in enumerate(self._attractions):
            fill_coordinates = attraction.fill()
            perimeter_coordinates = attraction.get_perimeter_coordinates()

            for coord in fill_coordinates:
                data[coord[1]][coord[0]] = 100 + index
            for coord in perimeter_coordinates:
                data[coord[1]][coord[0]] = 200 + index
    
        # 4. repeat for landmarks
        for coord in self.get_all_coordinates_for_region(self._landmarks):
            data[coord[1]][coord[0]] = 1

        # 5. assign the static map to the cache
        self._static_map = data

        # 6. return it back!
        return data

    def generate_colors(_self):
        selected_attraction = st.session_state.get("selected_attraction", None)
        
        user_location = "#3E62E5"
        field = "#C7E9B0" if selected_attraction is None else "#6E8361"
        pathways = "#FDC97CD6"
        selected_pathways = "#FF9F10D5"
        black = "#000000"

        if selected_attraction is not None:
            attractions, attraction_borders = zip(*[
                (x.get_color(), x.get_border_color())
                if x == selected_attraction else ("#00000067", "#00000067") 
                for x in _self._attractions
            ])
        else:
            attractions, attraction_borders = zip(*[
                (x.get_color(), x.get_border_color()) for x in _self._attractions
            ])

        all_colors = [user_location, field, pathways, selected_pathways] + list(attractions) + [black] + list(attraction_borders)

        boundaries = [-1.5, -0.5, 0.5, 1.5] + [99.5 + i for i in range(len(attractions) + 1)] + [199.5 + i for i in range(len(attractions) + 1)]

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
        fig, ax = plt.subplots(
            figsize=(3, 3),
            dpi=300
        )

        # 6. make the graph with the data, color map, boundary, and origin set to bottom left
        ax.imshow(
            data,
            cmap=ListedColormap(colors),
            norm=boundary_norm,
            interpolation="nearest",
            origin="lower"
        )

        fig.subplots_adjust(
            left=0,
            right=1,
            bottom=0,
            top=1
        )

        # 7. remove the axis / annotations there so it looks like a cohesive map
        ax.axis("off")

        return fig

    def get_user_click_position(self):
        """
        Get the current user's click position

        Returns:
            tuple[int, int]: (x, y) coordinates of user's click position
        """
        try:
            return st.session_state["user_click_position"]
        except KeyError:
            return None
    
    def set_user_click_position(self, position: tuple[int, int]):
        """
        Set the user's current click position to the input position

        Args:
            position (tuple[int, int]): Position to move user to
        """

        st.session_state.user_click_position = position
        
    def get_user_position(self):
        """
        Get the current user's position

        Returns:
            tuple[int, int]: (x, y) coordinates of user's position
        """
        try:
            return st.session_state["user_position"]
        except KeyError:
            return (0, (self._columns // 2))

    def set_user_position(self, position: tuple[int, int]):
        """
        Set the user's current position to the input position

        Args:
            position (tuple[int, int]): Position to move user to
        """

        st.session_state.user_position = position

    def user_step(self, direction: Direction, steps: int = 1):
        """
        Get the current user's position
    
        Args:
            direction (Direction): Direction to move.
            steps (int): Number of steps to take in the direction.
        """
        translation = [0, 0]

        if "north" in direction:
            translation[0] = 1 * steps
        if "south" in direction:
            translation[0] = -1 * steps
        if "east" in direction:
            translation[1] = 1 * steps
        if "west" in direction:
            translation[1] = -1 * steps

        user_x, user_y = self.get_user_position()
        translation_x, translation_y = translation

        final_position = (user_x + translation_x, user_y + translation_y)

        if not(0 <= final_position[0] < self._columns and 0 <= final_position[1] < self._rows):
            return

        content_at_point = self._get_static_map()[final_position[0]][final_position[1]]

        if content_at_point < 200:
            self.set_user_position(final_position)