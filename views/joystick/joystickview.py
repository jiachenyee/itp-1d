from views.view import View
import streamlit as st

from models.park import *
from views.stacks import *
from views.joystick.joystickbuttonview import JoystickButtonView

from typing import cast

class JoystickView(View):
    def __init__(self, park: Park) -> None:
        super().__init__()

        self._park = park

    def render(self) -> None:
        self._is_wasd_enabled = st.toggle("Enable WASD navigation (over arrow keys)", value=True)

        VStack(gap="small", contents=[
            self._create_arrow_keys_row("north"),
            self._create_arrow_keys_row(""),
            self._create_arrow_keys_row("south")
        ]).render()

    def _create_arrow_keys_row(self, base_direction: str) -> HStack:
        return HStack(gap="small", contents=[
            JoystickButtonView(cast(DIRECTION, f"{base_direction}west"), 
                               self._is_wasd_enabled, 
                               on_select=self._park.user_step),
            JoystickButtonView(cast(DIRECTION, f"{base_direction}"), 
                               self._is_wasd_enabled, 
                               on_select=self._park.user_step),
            JoystickButtonView(cast(DIRECTION, f"{base_direction}east"), 
                               self._is_wasd_enabled, 
                               on_select=self._park.user_step),
        ])