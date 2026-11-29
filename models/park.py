# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

import streamlit as st

from typing import Literal

from models.attraction import *
from models.pathway import *

import numpy as np

DIRECTION = Literal["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"]

# Create object Park, taking a list of Attraction and Pathways objects as parameters
class Park:

    # Initialize the Park object with a list of Attraction and Pathways objects, and optional rows and columns
    def __init__(self, attractions: list[Attraction], pathway: list[Pathway], rows:int=67, columns:int=67):
        self._static_map = None
        self._rows = rows
        self._columns = columns
        self._attractions = attractions
        self._pathways = pathway

    # Getters for the list of Attraction objects
    def get_attractions(self):
        return self._attractions
    
    # Getters for the list of Pathways objects
    def get_pathways(self):
        return self._pathways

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
    1 -> pathways
    2 -> selected_pathways 
    """
    def get_map_array(self):
        # 1. get the static version of the map - these are elements that wont change as the park progresses
        data = self._get_static_map().copy()

        # 2. place the user!
        (user_x, user_y) = self.get_user_position()
        data[user_y][user_x] = -1

        # 3. return it back!
        return data

    def _get_static_map(self):
        # 1. if the map exists in the cache, use it.
        if self._static_map is not None:
            return self._static_map
        
        # 2. create a 2d array of zeros the size of the park (rows and columns)
        data = np.zeros((self._rows, self._columns), dtype=int)
        
        # 3. for all the pathways, 
        for coord in self.get_all_coordinates_for_region(self._pathways):
            data[coord[1]][coord[0]] = 1
    
        # 4. for all the attractions, set the value at its coordinates to their number
        for (index, attraction) in enumerate(self._attractions):
            fill_coordinates = attraction.fill()
            perimeter_coordinates = attraction.get_perimeter_coordinates()

            for coord in fill_coordinates:
                data[coord[1]][coord[0]] = 100 + index
            for coord in perimeter_coordinates:
                data[coord[1]][coord[0]] = 200 + index
    

        # 5. assign the static map to the cache
        self._static_map = data

        # 6. return it back!
        return data

    # Getters for all coordinates of the Attraction and Pathways objects in the Park object
    """
    retrieves all the coordinates for both attractions and pathways
    """
    def get_all_coordinates(self):
        return self.get_all_coordinates_for_region(self._attractions) # + self.get_all_coordinates_for_region(self._pathways)

    """
    retrieves all the coordinates for either attractions or pathways
    """
    def get_all_coordinates_for_region(self, regions):
        region_coordinates = []

        # Loop through each region in the list of regions and fill the coordinates of the region
        for region in regions:
            region_coordinates += region.fill()

        return region_coordinates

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
            default_position = (self._columns // 2, 0)
            st.session_state["user_position"] = default_position
            return default_position

    def set_user_position(self, position: tuple[int, int]):
        """
        Set the user's current position to the input position

        Args:
            position (tuple[int, int]): Position to move user to
        """

        st.session_state.user_position = position

    def user_step(self, direction: DIRECTION, steps: int = 1):
        """
        Get the current user's position
    
        Args:
            direction (DIRECTION): Direction to move.
            steps (int): Number of steps to take in the direction.
        """
        translation = [0, 0]

        if "north" in direction:
            translation[1] = 1 * steps
        if "south" in direction:
            translation[1] = -1 * steps
        if "east" in direction:
            translation[0] = 1 * steps
        if "west" in direction:
            translation[0] = -1 * steps

        user_x, user_y = self.get_user_position()
        translation_x, translation_y = translation

        final_position = (user_x + translation_x, user_y + translation_y)

        if not(0 <= final_position[0] < self._columns and 0 <= final_position[1] < self._rows):
            return

        current_position = (user_x, user_y)
        pathway_cells = set(
            self.get_all_coordinates_for_region(self._pathways)
        )

        # Find whether the player is currently within an attraction.
        current_attraction = next(
            (
                attraction
                for attraction in self._attractions
                if (
                    current_position == attraction.get_entry_point()
                    or current_position in set(attraction.fill())
                )
            ),
            None,
        )

        if current_attraction is None:
            # Outside an attraction, movement is limited to paths and entry points.
            can_move = final_position in pathway_cells or any(
                final_position == attraction.get_entry_point()
                for attraction in self._attractions
            )
        else:
            # Inside an attraction, allow movement within its filled area.
            attraction_cells = set(current_attraction.fill())
            attraction_cells.difference_update(
    current_attraction.get_perimeter_coordinates()
)
            attraction_cells.add(current_attraction.get_entry_point())
            at_entry_point = current_position == current_attraction.get_entry_point()
            can_move = final_position in attraction_cells

            # Leave the attraction by stepping from its entry point onto a path.
            if at_entry_point and final_position in pathway_cells:
                can_move = True
            
        if can_move:
            self.set_user_position(final_position)

        (x, y) = final_position
        print(f"{{\"x\": {x}, \"y\": {y}}}, ", sep="")
