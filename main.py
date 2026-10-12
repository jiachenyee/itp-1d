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

attr = Attraction("67", "fewidjscs", [(4,2), (16,2), (16,12), (10,8), (4,12)], entry_point=(4,2))

park = Park(attractions=[attr], landmarks=[])
fig = park.map()
st.pyplot(fig)

print(attr)