from views.view import View
from models.park import Park
from models.attraction import Attraction

from typing import Callable

import streamlit as st

class ParkMapClickHandler(View):
    """
    Create click handler layer for park map.
    """
    
    def __init__(self, park: Park, on_select: Callable[[Attraction | None], None]) -> None:
        super().__init__()

        self._park = park
        self._on_select = on_select

        self.inject_css("""
            .st-key-park_overlay {
                position: absolute;
                top: 0;
                left: 0;
                width: 470px;
                height: 470px;
                z-index: 10;
            }
        """)

    def render(self):
        with st.container(key="park_overlay"):
            self._create_map_click_handler()

    def _create_map_click_handler(self):
        """
        Create click handler for the map.
        """
    
        component = st.components.v2.component( # pyright: ignore
            name="theme_park_click",
            html="""<div id="area"></div>""",
            css="""
            div {
                width: 470px;
                height: 470px;
                background-color: rgba(0,0,0,0);
                z-index: 5;
            }
            """,
            js="""
            export default function ({ parentElement, setStateValue }) {
                const area = parentElement.querySelector("#area");
    
                const onClick = (e) => {
                    const rect = area.getBoundingClientRect();
                    setStateValue("click", {
                        x: (e.clientX - rect.left) * 670 / 470 - 15,
                        y: ((rect.height - (e.clientY - rect.top)) * 670 / 470) - 15,  // flipped, 0,0 bottom-left
                    });
                };
    
                area.addEventListener("click", onClick);
                return () => area.removeEventListener("click", onClick);
            }
            """,
        )
    
        def _on_click_change():
            """
            Handle incoming clicks, determine the location of click, and set it to the seelcted_attraction.
            """
    
            click_data = st.session_state["theme_park_click"]["click"] if "theme_park_click" in st.session_state and "click" in st.session_state["theme_park_click"] else None
            if click_data:
                user_click_position = (click_data["x"]//10, click_data["y"]//10)
                self._park.set_user_click_position(user_click_position)
                content_at_point = self._park._get_static_map()[int(user_click_position[1])][int(user_click_position[0])]
    
                selected_attraction = self._park.get_attractions()[(content_at_point - 100)%100] if content_at_point >= 100 else None
                self._on_select(selected_attraction if selected_attraction else None)
    
        component(key="theme_park_click", on_click_change=_on_click_change)  
            