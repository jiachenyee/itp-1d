# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from models.park import Park
from models.attraction import Attraction
from services.pathfinder import find_path

import streamlit as st

class ParkController:
    def __init__(self, park: Park):
        self._park = park

    def get_selected_attraction(self) -> Attraction | None:
        """
        Get the selected_attraction
        
        Retrieves from `st.session_state`.

        Returns:
            Attraction: An attraction, if available. If not, None.
        """
        try:
            return st.session_state["selected_attraction"]
        except KeyError:
            return None

    def deselect_attraction(self):
        """
        Deselect the current attraction
        """
        st.session_state.selected_attraction = None

    def set_selected_attraction(self, attraction, toggles: bool = False):
        """
        Set for selected_attraction
        
        Where it assigns into the `st.session_state`.

        Args:
            attraction (Attraction): Attraction to set to.
            toggles (bool): When set to true, if the new value is equal to the previous value, it will set `selected_attraction` to None.
        """
        if self.get_selected_attraction() == attraction and toggles:
            st.session_state.selected_attraction = None
        else:
            st.session_state.selected_attraction = attraction

    def filtered_attractions(self, search_query: str, sort_option: str = "Name"):
        """
        Perform a case-insensitive filter of attractions based on a search query

        Filters using the attraction's name and description.

        Args: 
            search_query (str): The target string.
        
        Returns:
            list[Attraction]: A list of attractions matching the search query.
        """
        st.session_state["sort_option"] = sort_option
        attractions = []
        if search_query == "":
            attractions = self._park._attractions
        else:
            for attraction in self._park._attractions:
                if attraction.case_insensitive_contains(search_query):
                    attractions.append(attraction)
        if sort_option == "Rating":
            return sorted(attractions, key=lambda x: x.get_rating(), reverse=True)
        elif sort_option == "Distance":
            user_position = self._park.get_user_position()
            return sorted(attractions, key=lambda x: x.distance_to(user_position), reverse=False)
        else:
            return sorted(attractions, key=lambda x: x.get_name())

    def add_rating(self, attraction: Attraction, rating: float):
        attraction.add_rating(rating)

        if rating>=3:
            st.balloons()
        else:
            st.snow()

    def get_navigation_path(self) -> list[tuple[int, int]]:
        target_attraction = self.get_selected_attraction()

        if target_attraction is None:
            return []

        start = self._park.get_user_position()
        goal = target_attraction.get_entry_point()

        pathway_cells = set(
            self._park.get_all_coordinates_for_region(
                self._park.get_pathways()
            )
        )

        # When the player is on a pathway, route directly through the pathway
        # network to the selected attraction's entry point.
        if start in pathway_cells:
            path = find_path(start, goal, pathway_cells | {goal})
            return path or []

        # If the player is inside an attraction, first route them to that
        # attraction's entry point, then continue along pathways.
        current_attraction = next(
            (
                attraction
                for attraction in self._park.get_attractions()
                if (
                    start == attraction.get_entry_point()
                    or start in set(attraction.fill())
                )
            ),
            None,
        )

        if current_attraction is None:
            return []

        current_entry = current_attraction.get_entry_point()
        interior_cells = set(current_attraction.fill())
        interior_cells.difference_update(
            current_attraction.get_perimeter_coordinates()
        )
        interior_cells.update({start, current_entry})

        path_to_exit = find_path(start, current_entry, interior_cells)
        if path_to_exit is None:
            return []

        path_from_exit = find_path(
            current_entry,
            goal,
            pathway_cells | {current_entry, goal},
        )
        if path_from_exit is None:
            return []

        return path_to_exit[:-1] + path_from_exit

    
