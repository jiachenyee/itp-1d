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

# Defines attr as an Attraction object with a name, description, perimeter coordinates, and entry point
attr = Attraction("67", "fewidjscs", [(4,2), (16,2), (16,12), (10,8), (4,12)], entry_point=(4,2))
landmark = Landmark("67", [(40,20), (50,20), (50,10), (20,20)])

park = Park(attractions=[attr], landmarks=[landmark])
fig = park.map()
st.pyplot(fig)

print(attr)
print(landmark)