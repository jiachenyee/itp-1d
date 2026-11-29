# from views.view import View
# from models.park import Park
# from models.attraction import Attraction

# from typing import Callable

# import streamlit as st

# class ParkMapClickHandler(View):
#     """
#     Create click handler layer for park map.
#     """
    
#     def __init__(self, park: Park, on_select: Callable[[Attraction | None], None]) -> None:
#         super().__init__()

#         self._park = park
#         self._on_select = on_select

#         self.inject_css("""
#             .st-key-park_overlay {
#                 position: absolute;
#                 top: 0;
#                 left: 0;
#                 width: 470px;
#                 height: 470px;
#                 z-index: 10;
#             }
#         """)

#     def render(self):
#         with st.container(key="park_overlay"):
#             self._create_map_click_handler()

#     def _create_map_click_handler(self):
#         """
#         Create click handler for the map.
#         """
#         attractions =self._park.get_attractions()
        
#         # Create HTML for the attractions' emojis
#         html_emoji = """<div id="area">
#         """
#         for i in attractions:
#             html_emoji += f"""<div class="attraction_emoji" id="attraction_{attractions.index(i)}">
#                 {i.get_emoji()}
#             </div>
#             """
#         else:
#             html_emoji += """</div>"""

#         #Create CSS for the attractions' emojis
#         css_emoji = """
#         div#area {
#             width: 470px;
#             height: 470px;
#             background-color: rgba(0,0,0,0);
#             z-index: 5;
#         }
#         .attraction_emoji {
#             position: absolute;
#             display: flex;
#             align-items: center;
#             flex-direction: column;
#             justify-content: space-evenly;
#             border: 1px solid black;
#             height: 30px;
#             width: 30px;
#         }
#         .attraction {
#                 position: absolute;
#                 font-size: 20px;
#                 z-index: 5;
#             }
#         """
#         for i in attractions:
#             css_emoji += f"""div#attraction_{attractions.index(i)} {{
#                 left: {i.get_center_of_mass()[0]/67*440+4.5}px;
#                 top: {((67-i.get_center_of_mass()[1])/67*440)-5}px;
#             }}
#             """
#             print(i.get_center())

#         attractions = self._park.get_attractions()
#         component = st.components.v2.component( # pyright: ignore
#             name="theme_park_click",
#             html=html_emoji,
#             css=css_emoji,
#             js="""
#             export default function ({ parentElement, setStateValue }) {
#                 const area = parentElement.querySelector("#area");
    
#                 const onClick = (e) => {
#                     const rect = area.getBoundingClientRect();
#                     setStateValue("click", {
#                         x: (e.clientX - rect.left) * 680 / 470 - 15,
#                         y: ((rect.height - (e.clientY - rect.top)) * 680 / 470 - 15),  // flipped, 0,0 bottom-left
#                     });
#                 };
    
#                 area.addEventListener("click", onClick);
#                 return () => area.removeEventListener("click", onClick);
#             }
#             """,
#         )
    
#         def _on_click_change():
#             """
#             Handle incoming clicks, determine the location of click, and set it to the seelcted_attraction.
#             """
    
#             click_data = st.session_state["theme_park_click"]["click"] if "theme_park_click" in st.session_state and "click" in st.session_state["theme_park_click"] else None
#             if click_data:
#                 user_click_position = (click_data["x"]/10, click_data["y"]/10)
#                 self._park.set_user_click_position(user_click_position)
#                 content_at_point = self._park._get_static_map()[int(user_click_position[1])][int(user_click_position[0])]
    
#                 selected_attraction = self._park.get_attractions()[(content_at_point - 100)%100] if content_at_point >= 100 else None
#                 self._on_select(selected_attraction if selected_attraction else None)
    
#         component(key="theme_park_click", on_click_change=_on_click_change)  
            

from views.view import View
from models.park import Park
from models.attraction import Attraction

from typing import Callable

import streamlit as st
from streamlit_image_coordinates import streamlit_image_coordinates
from PIL import Image, ImageDraw

map_size = 470
map_cell = 67
map_padding = 15
map_usable_size = map_size - 2 * map_padding
cell_size = map_usable_size / map_cell

class ParkMapClickHandler(View):
    """
    Create click handler layer for park map.
    """

    def __init__(
        self,
        park: Park,
        on_select: Callable[[Attraction | None], None],
        show_hitboxes: bool = False,  # True = draw hitboxes (debugging only)
    ) -> None:
        super().__init__()

        self._park = park
        self._on_select = on_select
        self._show_hitboxes = show_hitboxes

        # Makes it so that it is an overlay on top of the map and emojis, not below them
        self.inject_css("""
            .st-key-park_overlay {
                position: absolute;
                top: 0;
                left: 0;
                width: 470px;
                height: 470px;
                z-index: 10;
            }
            .st-key-park_click_layer {
                position: absolute;
                top: 0;
                left: 0;
                width: 470px;
                height: 470px;
                z-index: 20;   /* above the emojis */
            }
        """)

    def render(self):
        with st.container(key="park_overlay"):
            self._create_emoji_layer()
            with st.container(key="park_click_layer"):
                self._create_map_click_handler()

    def _create_emoji_layer(self):
        """
        Display each attraction's emoji.
        """
        attractions = self._park.get_attractions()

        # Create HTML for the attractions' emojis
        html_emoji = """<div id="area">"""

        # Create CSS for the attractions' emojis
        css_emoji = """div#area {
            width: 470px;
            height: 470px;
            background-color: rgba(0,0,0,0);
            z-index: 5;
            pointer-events: none;
        }
        .attraction_emoji {
            position: absolute;
            display: flex;
            align-items: center;
            flex-direction: column;
            justify-content: space-evenly;
            height: 30px;
            width: 30px;
            pointer-events: none;
        }
        .attraction {
            position: absolute;
            font-size: 20px;
            z-index: 5;
        }
        """

        for i in attractions:
            # Create a div for each attraction's emoji
            html_emoji += f"""<div class="attraction_emoji" id="attraction_{attractions.index(i)}">
                {i.get_emoji()}
            </div>
            """

            # Create CSS for each attraction's emoji position, center of mass of the attraction
            css_emoji += f"""div#attraction_{attractions.index(i)} {{
                left: {((i.get_center_of_mass()[0]+0.7)/map_cell)*map_usable_size}px;
                top: {((map_cell-i.get_center_of_mass()[1])/map_cell*map_usable_size)-5}px;
            }}
            """
        else:
            html_emoji += """</div>""" # Close the div for the area

        # Emoji layer as a component (same as previous but without the JS)
        component = st.components.v2.component(
            name="theme_park_emojis",
            html=html_emoji,
            css=css_emoji,
        )
        component(key="theme_park_emojis")

    # Creating the click handler
    def _create_click_image(self) -> Image.Image:
        """
        Create the transparent image that sits on top of the map.
        """

        # New Image, transparent, RGBA, 470x470
        img = Image.new("RGBA", (map_size, map_size), (0, 0, 0, 0))

        # Debugging: draw hitboxes for each attraction and pathway, so you can see what is being clicked on
        if self._show_hitboxes:
            draw = ImageDraw.Draw(img)
            static_map = self._park._get_static_map()
            colors = [(255, 0, 0), (0, 160, 0)]

            for cell_y in range(len(static_map)):
                for cell_x in range(len(static_map[cell_y])):
                    content = static_map[cell_y][cell_x]
                    if content < 100:
                        continue
                    # Only two colours: Inside and border
                    r, g, b = colors[content//100-1]
                    left = cell_x * cell_size + map_padding
                    right = (cell_x + 1) * cell_size + map_padding

                    # y is flipped (0,0 is bottom-left on the map)
                    top = (map_cell - (cell_y + 1)) * cell_size + map_padding
                    bottom = (map_cell - cell_y) * cell_size + map_padding
                    
                    # Draw a rectangle for the hitbox, with some transparency
                    draw.rectangle(
                        [left, top, right, bottom],
                        fill=(r, g, b, 67),
                        outline=(r, g, b, 200),
                    )
        return img

    def _create_map_click_handler(self):
        """
        Create click handler for the map.
        """

        # Using streamlit_image_coordinates to get the click coordinates on the image
        click_data = streamlit_image_coordinates(
            self._create_click_image(),
            width=map_size,
            height=map_size,
            key="theme_park_click",
        )

        # If the user clicks outside the image, click_data will be None
        if not click_data:
            return None

        # The component returns its last click on every rerun
        if st.session_state.get("_theme_park_last_click") == click_data["unix_time"]:
            return None
        st.session_state["_theme_park_last_click"] = click_data["unix_time"]

        self._on_click(click_data)


    def _on_click(self, click_data: dict):
        """
        Handle incoming clicks, determine the location of click, and set it to the selected_attraction.
        """

        # Convert from the displayed image size to 470px layout
        position_x = click_data["x"] * map_size / click_data["width"]
        position_y = click_data["y"] * map_size / click_data["height"]

        # Exact inverse of the hitbox/emoji mapping (y flipped, 0,0 bottom-left)
        cell_x = (position_x - map_padding) / cell_size
        cell_y = map_cell - (position_y - map_padding) / cell_size

        # If the click is outside the map, select None
        user_click_position = (cell_x, cell_y)
        static_map = self._park._get_static_map()
        if not (0 <= cell_x < len(static_map[0]) and 0 <= cell_y < len(static_map)):
            self._on_select(None)
            return

        # Set the user click position in the park model, so that the map can display the user's location
        self._park.set_user_click_position(user_click_position)
        content_at_point = static_map[int(cell_y)][int(cell_x)]

        # Select the attraction based on the content of the static map at the clicked cell. If it's not an attraction, select None.
        selected_attraction = self._park.get_attractions()[(content_at_point - 100) % 100] if content_at_point >= 100 else None
        self._on_select(selected_attraction if selected_attraction else None)
        st.rerun()  # so the rest of the page sees the new selection