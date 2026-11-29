# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from models.attraction import Attraction
from models.attractionqueue import AttractionQueue

import streamlit as st

class JoinQueueButton(View):
    """
    Creates the Join Queue button, along with the join queue popup
    """
    
    def __init__(self, attraction: Attraction) -> None:
        super().__init__()

        self._attraction = attraction

    def render(self) -> None:
        if st.button("join"):
            self.show_popup()

    @st.dialog("Join Queue")
    def show_popup(self):
        st.write(f"""
        ### {self._attraction.get_name()}
        Name
        """)

        name = st.text_input("Name")

        if st.button("submit"):
            queue: AttractionQueue = self._attraction.get_queue()
            queue.enqueue(name)
            st.rerun()