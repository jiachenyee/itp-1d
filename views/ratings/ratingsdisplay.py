# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from models.attraction import Attraction

from controllers.park_controller import ParkController

import streamlit as st

from views.foundations import *
from views.stacks import *
from views.conditional import *
from views.rawview import *

class RatingsDisplay(View):
    """
    Displays the ratings title, shows the ratings stars counter, and a submit button if a rating is set.

    ## Interface
    ```
    Text: Rating: 3.5 / 5
    st.feedback: ⭐️⭐️⭐️⭐️⭐️
    if attraction_rating != None:
        Button("submit rating")
    ```
    """
    def __init__(self, attraction: Attraction, controller: ParkController) -> None:
        super().__init__()

        self._attraction = attraction
        self._controller = controller

    def make(self):
        attraction_rating: int | None = st.session_state.get("attraction_rating", None)

        return VStack([
            Text(f"Rating: {self._attraction.get_rating():.1f}/5.0"),
            RawView(st.feedback, options="stars", key="attraction_rating"),
            If(attraction_rating is not None, 
               lambda:Button("submit rating", 
                             on_click=self._controller.add_rating, 
                             args=(self._attraction, attraction_rating+1,))) # pyright: ignore
        ])