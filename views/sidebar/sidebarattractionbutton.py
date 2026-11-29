# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from views.stacks import *

from models.attraction import Attraction

from views.foundations import *

from typing import Callable

class SidebarAttractionButton(View):
    """
    Create each individual button that represent an Attraction in the sidebar. 
    
    This button also changes state when it is the selected attraction with a more highlighted prominent style.
    """

    def __init__(self, attraction: Attraction, selected_attraction: Attraction | None, on_select: Callable[[Attraction, bool], None]) -> None:
        super().__init__()

        self._attraction = attraction
        self._selected_attraction = selected_attraction

        self._on_select = on_select

    def make(self):
        """
        Create each individual attraction button in the attractions list in the sidebar.
        """
    
        # 1. Create a key to reference the button via CSS
        key = f"attraction_{self._attraction.key()}"
    
        # 2. Retrieve the color for the attraction; assigned to a variable because we're going to need this a lot.
        color = self._attraction.get_color()
    
        # 3. Create CSS style
        #    Hide background color if it is not the currently selected attraction, otherwise, use the attraction's color
        self.inject_css(f"""
        .st-key-{key} button {{
            background-color: {color if self._selected_attraction == self._attraction else "#00000000"};
            color: #222222;
            border: none;
        }}
        .st-key-{key} button:hover {{
            background-color: {color}67;
            color: black;
            border-color: {color};
            filter: brightness(1.1);
        }}
        """)

        # 4. Create the button!
        sort_option = st.session_state.get("sort_option")
        if sort_option == "Rating":
            attraction_label = f"{self._attraction.get_name()}, {self._attraction.get_rating()}⭐"
        elif sort_option == "Distance":
            user_position = st.session_state.get("user_position")
            attraction_label = f"{self._attraction.get_name()}, {round(self._attraction.distance_to(user_position),2)}km"
        else:
            attraction_label = f"{self._attraction.get_name()}"

        return Button(attraction_label,
                      type="primary", 
                      icon=self._attraction.get_emoji(), 
                      use_container_width=True, 
                      on_click=self._on_select, 
                      args=(self._attraction,True,), 
                      key=key)