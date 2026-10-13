import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from park import *

import json

class App:

    def load_park(self):
        with open("map.json", "r") as file:
            data = json.load(file)

            attractions = []
            for attraction_data in data["attractions"]:
                attractions.append(Attraction.from_json(attraction_data))

        
        return Park(attractions=attractions, landmarks=[])

    def __init__(self):
        self._selected_attraction = None

        # Displays a title and a message
        st.write("""
        # pratik's fabulous theme park!
        find your way around!
        """)

        map_column, sidebar_column = st.columns([0.7, 0.3])

        landmark = Landmark("67", [(40,20), (50,20), (50,10), (20,20)])

        self._park = self.load_park()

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