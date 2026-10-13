import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from park import *

# Displays a title and a message
st.write("""
# My first app
Hello *world!*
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

# Defines attr as an Attraction object with a name, description, perimeter coordinates, and entry point
attr = Attraction(name="67", 
                  description="fewidjscs", 
                  region_polygon_vertices=[(3,0),(5,0),(5,1),(6,1),(6,2),(7,2),(7,5),(6,5),(6,8),(7,8),(7,10),(8,10),(8,12),(7,12),(7,13),(5,13),(5,14),(3,14),(3,13),(2,13),(2,12),(1,12),(1,6),(0,6),(0,2),(1,2),(1,1),(3,1),(3,0)], 
                  entry_point=(5,0), 
                  coordinate_space_origin=(attr_x, attr_y))
landmark = Landmark("67", [(40,20), (50,20), (50,10), (20,20)])

park = Park(attractions=[attr], landmarks=[landmark])
fig = park.get_map()
st.pyplot(fig)

print(attr)
print(landmark)