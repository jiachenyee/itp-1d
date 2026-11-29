# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from views.conditional import *
from views.foundations import *
from views.stacks import *

from views.sidebar.sidebarattractionlist import SidebarAttractionList
from views.sidebar.sidebarattractiondetailview import SidebarAttractionDetailView

import streamlit as st

from controllers.park_controller import ParkController

class SidebarView(View):
    """
    Create the sidebar view that contains the search bar, sort picker, list of attractions, and if available, the attraction detail view. 
    """

    def __init__(self, park_controller: ParkController) -> None:
        super().__init__()
        self._park_controller = park_controller

    def render(self) -> None:
        # 1. Create the search bar
        search_query = st.text_input("Search", type='search', label_visibility="hidden", live=True)

        # 2. Create sort picker
        option = st.selectbox("Sort by", ["Name", "Rating", "Distance"], label_visibility="visible")

        # 3. Filter search results and sort it based on the preferences
        search_results = self._park_controller.filtered_attractions(search_query, sort_option=option)

        # 4. Retrieve the selected attraction from the controller
        selected_attraction = self._park_controller.get_selected_attraction()

        total_height = 422.0

        # 5. Create interface
        VStack([
            SidebarAttractionList(total_sidebar_height=total_height, 
                                  search_query=search_query, 
                                  selected_attraction=selected_attraction, 
                                  search_results=search_results, 
                                  on_select=self._park_controller.set_selected_attraction),
            If(selected_attraction != None, 
               lambda:SidebarAttractionDetailView(total_height=total_height, 
                                                  selected_attraction=selected_attraction, 
                                                  controller=self._park_controller,
                                                  on_dismiss=self._park_controller.deselect_attraction)
            )
        ]).render()