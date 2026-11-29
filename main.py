# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

import streamlit as st

from services import mapimporter

from views.stacks import *
from views.foundations import *

from views.parkmap.parkmapsectionview import ParkMapSectionView
from views.joystick.joystickview import JoystickView
from views.sidebar.sidebarview import SidebarView

from controllers.park_controller import ParkController


class App:
    def __init__(self):
        self.inject_global_styles()

        self._park = mapimporter.MapImporter.load_park()
        st.session_state.park_controller = ParkController(park=self._park)
        controller = st.session_state.park_controller

        body = VStack(gap="small", contents=[
            Text("""
                # emotional rollercoaster
                navigate around the ups and downs!!!!!
            """),
            HStack(columns=[0.7, 0.3], 
                   gap="small", 
                   contents=[
                       ParkMapSectionView(park=self._park, 
                                          controller = controller,
                                          on_select=st.session_state.park_controller.set_selected_attraction),
                       SidebarView(park_controller=st.session_state.park_controller)
                   ]),
            JoystickView(park=self._park)
        ])
        
        body.render()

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
        </style>
        """)

App()

