from models.park import Park
from models.attraction import Attraction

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
        
        attractions = []
        if search_query == "":
            attractions = self._park._attractions
        else:
            for attraction in self._park._attractions:
                if attraction.case_insensitive_contains(search_query):
                    attractions.append(attraction)
            print(sort_option)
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
