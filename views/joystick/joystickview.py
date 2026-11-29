# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
import streamlit as st

from models.park import *
from views.stacks import *
from views.joystick.joystickbuttonview import JoystickButtonView

from typing import cast, Literal

class JoystickView(View):
    """
    Create the joystick view that comprises of 4 joystick buttons in rows
    
    The alignment is done by simply having more buttons with zero opacity beside them.

    ## Interface
    ```
    Toggle: Enable WASD navigation (over arrow keys)

         UP
    LEFT    RIGHT
        DOWN
    ```
    """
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

    def _create_arrow_keys_row(self, 
                               base_direction: Literal["north", "south", ""]) -> HStack:
        """
        Create individual rows for each set of arrow keys.

        Args:
            base_direction (Literal["north", "south", ""]): The base direction, either "north", "south", or an empty string for center
        
        Returns:
            HStack: A HStack view with 3 Joystick buttons, stacked horizontally.
        """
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