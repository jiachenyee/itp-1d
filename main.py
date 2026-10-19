from datetime import datetime
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from park import *
from attractionqueue import *

import json

class App:
    def get_map(self):
        """
        Gets the persisted map file if available. If not, it creates a brand new map.

        Retrieves map.json if it exists, otherwise, it copies map_template.json and creates map.json.

        Returns: 
            dict: The map data.
        """
        try:
            with open("map.json", "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            with open("map_template.json", "r", encoding="utf-8") as file:
                data = json.load(file)
            with open("map.json", "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

        return data

    @st.cache_data
    def load_park(_self):
        """
        Load the park's information from the JSON file.

        Returns: 
            Park: The decoded Park value.
        """
        data = _self.get_map()
        
        attractions = []
        for attraction_data in data["attractions"]:
            attractions.append(Attraction.from_json(attraction_data))

        pathways = []
        for pathway in data["pathways"]:
            pathways.append(Pathway.from_json(pathway))
        
        return Park(attractions=attractions, pathway=pathways)

    def __init__(self):
        self.inject_global_styles()

        st.write("""
        # emotional rollercoaster
        navigate around the ups and downs!!!!!
        """)

        map_column, sidebar_column = st.columns([0.7, 0.3])

        self._park = self.load_park()

        fig = self._park.get_map()
        
        plt.close(fig)

        with map_column:
            with st.container(key="park_wrap"):
                st.pyplot(fig, width=470)
                with st.container(key="park_overlay"):
                    self._create_map_click_handler()

        with sidebar_column:
            self._create_sidebar_column()

        self._create_arrow_keys()

    def _create_map_click_handler(self):
        """
        Create click handler for the map.
        """

        component = st.components.v2.component(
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
                self._park.set_user_click_position((click_data["x"]//10, click_data["y"]//10))
                content_at_point = self._park._get_static_map()[int(self._park.get_user_click_position()[1])][int(self._park.get_user_click_position()[0])]

                selected_attraction = self._park.get_attractions()[(content_at_point - 100)%100] if content_at_point >= 100 else None
                self.set_selected_attraction(selected_attraction if selected_attraction else None, toggles=True)

        component(key="theme_park_click", on_click_change=_on_click_change)  
            

    def _create_sidebar_column(self):
        """
        Create sidebar column which contains the search bar, sort picker, and the list of attractions.
        """

        search_query = st.text_input("Search", type='search', label_visibility="hidden", live=True)
        option = st.selectbox("Sort by", ["Name", "Rating", "Distance"], label_visibility="visible")

        search_results = self.filtered_attractions(search_query, sort_option=option)

        selected_attraction = self.get_selected_attraction()

        total_height = 422.0
        with st.container(height=int(total_height * (1 if selected_attraction == None else 0.3)),
                          gap="xxsmall"):
            if len(search_results) == 0:
                st.write(f"🔍\n\n**no results for \"{search_query}\"**\n\ncheck the spelling or try a new search.")
            for attraction in search_results:
                self._create_attraction_button(attraction)

        if selected_attraction != None:
            with st.container(height=int(total_height * 0.7), gap="xxsmall"):
                (col1, col2) = st.columns([0.8, 0.2], vertical_alignment="top")

                with col1:
                    st.write(f"**{selected_attraction.get_name()}**")

                with col2:
                    st.button("", 
                              type="tertiary",
                              icon=":material/close:",
                              on_click=self.deselect_attraction)

                st.write(f"{selected_attraction.get_description()}")
                st.write(f"Rating: {selected_attraction.get_rating():.1f}/5.0")
                rating_latest = st.feedback(options="stars", key="attraction_rating")
                if rating_latest is not None:
                    st.button("submit rating", on_click=selected_attraction.add_rating, args=(rating_latest+1,))   

                queue: AttractionQueue = selected_attraction.get_queue()
                queue_length = len(queue.get_active_tickets())
                st.write(f"""
                ---

                **queue**
                
                there {"are" if queue_length != 1 else "is"} {queue_length} in queue.
                """)                

                lhs, rhs = st.columns(2)
                with lhs:
                    if st.button("join"):
                        self.show_queue_popup(selected_attraction)

                with rhs:
                    if st.button("status"):
                        self.show_queue_status_popup(selected_attraction)

    def _create_attraction_button(self, attraction: Attraction):
        """
        Create each individual attraction button in the attractions list in the sidebar.
        """

        # 1. Create a key to reference the button via CSS
        key = f"attraction_{attraction.key()}"

        # 2. Retrieve the color for the attraction; assigned to a variable because we're going to need this a lot.
        color = attraction.get_color()

        # 3. Create CSS style
        #    Hide background color if it is not the currently selected attraction, otherwise, use the attraction's color
        st.html(f"""
        <style>
            .st-key-{key} button {{
                background-color: {color if self.get_selected_attraction() == attraction else "#00000000"};
                color: #222222;
                border: none;
            }}
            .st-key-{key} button:hover {{
                background-color: {color}67;
                color: black;
                border-color: {color};
                filter: brightness(1.1);
            }}
        </style>
        """)

        # 4. Create the button!
        st.button(attraction.get_name(),
                  type="primary", 
                  icon=attraction.get_emoji(), 
                  use_container_width=True, 
                  on_click=self.set_selected_attraction, 
                  args=(attraction,True,), key=key)

    def get_selected_attraction(self):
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

    def _create_arrow_keys(self):
        """
        Create the arrow keys and WASD toggle
        """

        is_wasd_enabled = st.toggle("Enable WASD navigation (over arrow keys)", value=True)
        with st.container(horizontal=True, gap="small"):
            st.button("", 
                      width=40, 
                      key="arrow_key_northwest", 
                      disabled=True)
            st.button("↑",
                      width=40, 
                      key="arrow_key_north", 
                      on_click=self._park.user_step, 
                      args=("north",), 
                      shortcut="W" if is_wasd_enabled else "ArrowUp")
            st.button("", 
                      width=40, 
                      key="arrow_key_northeast", 
                      disabled=True)
        with st.container(horizontal=True, gap="small"):
            st.button("←", 
                      width=40, 
                      key="arrow_key_west", 
                      on_click=self._park.user_step, 
                      args=("west",), 
                      shortcut="A" if is_wasd_enabled else "ArrowLeft")
            st.button("", 
                      width=40, 
                      key="arrow_key_center", 
                      disabled=True)
            st.button("→", 
                      width=40,
                      key="arrow_key_east", 
                      on_click=self._park.user_step, 
                      args=("east",), 
                      shortcut="D" if is_wasd_enabled else "ArrowRight")
        with st.container(horizontal=True, gap="small"):
            st.button("", 
                      width=40, 
                      key="arrow_key_southwest", 
                      disabled=True)
            st.button("↓", 
                      width=40, 
                      key="arrow_key_south", 
                      on_click=self._park.user_step, 
                      args=("south",), 
                      shortcut="S" if is_wasd_enabled else "ArrowDown")
            st.button("", 
                      width=40, 
                      key="arrow_key_southeast", 
                      disabled=True)

    @st.dialog("Join Queue")
    def show_queue_popup(self, attraction: Attraction):
        st.write(f"""
        ### {attraction.get_name()}
        Name
        """)

        name = st.text_input("Name")

        if st.button("Submit"):
            queue: AttractionQueue = attraction.get_queue()
            queue.enqueue(name)
            st.rerun()

    def _create_ticket_row(self, ticket: QueueTicket):
        completion_time = ticket.get_completion_time().strftime("%I:%M:%S %p")
        serving_time = ticket.get_serving_time().strftime("%I:%M:%S %p")
        with st.container(border=True):
            st.write(f"**{ticket.get_username()}**\n\nfrom {serving_time} - {completion_time}")

    @st.dialog("Queue Status")
    def show_queue_status_popup(self, attraction: Attraction):
        # 1. get the queue from the attraction
        queue = attraction.get_queue()

        # 2. create a header with the title the display the queue's estimated wait time
        st.write(f"""
            ### {attraction.get_name()}
            estimated wait time: {queue.get_wait_time_string()}
            """)

        # 3. extract the tickets, use copy it because this function mutates the tickets to 
        #    render it, but we dont want to mutate the underlying array within AttractionQueue
        tickets = queue.get_active_tickets().copy()

        # 4. show empty state if there are no tickets
        if len(tickets) == 0:
            st.write("looks like there's no one in line.")
        else:
            # 5. otherwise, if there are tickets in progress, show in a different section
            if tickets[0].get_state() == "IN PROGRESS":
                st.write("🟢 currently being served")
                self._create_ticket_row(tickets[0])
                tickets.pop(0)

            # 6. then show the other tickets waiting in line here
            if len(tickets) != 0:
                st.write("🟡 waiting in line")
                with st.container(border=True):
                    for ticket in tickets:
                        self._create_ticket_row(ticket)
        
        if st.button("Done"):
            st.rerun()

    def inject_global_styles(self):
        """
        Inject css styles
        """

        st.html("""
        <style>
        .stTextInput > label {
            display: none;
        }
        
        .stButton > button {
            justify-content: flex-start;
            text-align: left;
        }
        .stButton > button > div {
            justify-content: flex-start;
            text-align: left;
        }

        [class*="st-key-arrow_key_"] button kbd {
            display: none !important;
        }
        [class*="st-key-arrow_key_"] button {
            justify-content: center;
            text-align: center;
        }

        [class*="st-key-arrow_key_"] button > div {
            justify-content: center;
            text-align: center;
        }

        .st-key-park_wrap {
            position: relative;
            width: 470px;
        }
        .st-key-park_overlay {
            position: absolute;
            top: 0;
            left: 0;
            width: 470px;
            height: 470px;
            z-index: 10;
        }
        </style>
        """)

App()

