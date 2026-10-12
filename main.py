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

# Displays a map of the park with attractions and landmarks
park = Park(attractions=[Attraction("67", "fewidjscs", [(4,2), (16,2), (16,12), (10,8), (4,12)])], landmarks=[])

# Displays the map of the park using matplotlib and streamlit
fig = park.map()
st.pyplot(fig)

