import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from attraction import *
from park import *

st.write("""
# My first app
Hello *world!*
""")

park = Park(attractions=[Attraction("67", "fewidjscs", [(1, 5), (8, 10), (20, 3)])], landmarks=[])
fig = park.map()
st.pyplot(fig)
