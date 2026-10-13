import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from park import *

class App:
    def __init__(self):
        # Displays a title and a message
        st.write("""
        # pratik's fabulous theme park!
        find your way around!
        """)

        attr_x = st.slider(
            "attraction x",
            min_value=0,
            max_value=67,
            value=5,
            step=1
        )

        attr_y = st.slider(
            "attraction y",
            min_value=0,
            max_value=67,
            value=5,
            step=1
        )

        map_column, sidebar_column = st.columns([0.7, 0.3])

        # CREATE SAMPLE ATTRACTIONS FOR TESTING (TO REMOVE) 
        attraction_names = [
            ("Perry's Playroom", "🧸"),
            ("Felix's Favorite Flower", "🌸"),
            ("Norman's Neverland", "🏝️"),
            ("Shijie's Studio", "🎨"),
            ("Bernie's Ballroom", "💃"),
            ("Chee Liong's Chilling Chamber", "🧊"),
            ("Gordon's Gameroom", "🎮"),
            ("Evelyn's Escape Room", "🗝️"),
            ("Eng Ying's Emporium", "🛍️"),
            ("Daniel's Dojo", "🥋"),
            ("Shawndy's Sanctuary", "🌿"),
        ]
        
        attractions = []
        for (name, emoji) in attraction_names:
            attractions.append(
                Attraction(name=name, 
                           emoji=emoji,
                           description="fewidjscs", 
                           region_polygon_vertices=[(3,0),(5,0),(5,1),(6,1),(6,2),(7,2),(7,5),(6,5),(6,8),(7,8),(7,10),(8,10),(8,12),(7,12),(7,13),(5,13),(5,14),(3,14),(3,13),(2,13),(2,12),(1,12),(1,6),(0,6),(0,2),(1,2),(1,1),(3,1),(3,0)], 
                           entry_point=(5,0), 
                           coordinate_space_origin=(attr_x, attr_y))
            )
        landmark = Landmark("67", [(40,20), (50,20), (50,10), (20,20)])

        self._park = Park(attractions=attractions, landmarks=[landmark])
        fig = self._park.get_map()
        with map_column:
            st.pyplot(fig)

        with sidebar_column:
            search_query = st.text_input("Search", type='search', label_visibility="hidden", live=True)
            st.markdown("""
            <style>
            .stButton > button {
                justify-content: flex-start;
                text-align: left;
            }
            </style>
            """, unsafe_allow_html=True)
            with st.container(height=400):
                for attraction in self._park.get_attractions():
                    st.button(attraction.get_name(), type="tertiary", icon=attraction.get_emoji())

App()