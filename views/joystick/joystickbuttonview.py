# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View

from models.park import DIRECTION

from typing import Callable

from views.foundations import Button

class JoystickButtonView(View):
    """
    Create an individual joystick button.    
    """

    def __init__(self, 
                 direction: DIRECTION, 
                 is_wasd_enabled: bool, 
                 on_select: Callable[[DIRECTION], None]) -> None:
        super().__init__()

        # 1. Assign class variables for the direction and the on_select handler.
        self._direction = direction
        self._on_select = on_select
        
        # 2. Set the icon, keyboard shortcut, and whether the button is enabled, for the given `direction`
        self._keyboard_shortcut = None
        self._is_enabled = True

        # 2.1. Match direction against north, south, east, and west, and set the values.
        #      As `direction` could theoretically support northwest, southwest, etc., this disables those additional directions
        match(direction):
            case "north":
                self._icon = "↑"
                self._keyboard_shortcut = "W" if is_wasd_enabled else "ArrowUp"
            case "south":
                self._icon = "↓"
                self._keyboard_shortcut = "S" if is_wasd_enabled else "ArrowDown"
            case "east":
                self._icon = "→"
                self._keyboard_shortcut = "D" if is_wasd_enabled else "ArrowRight"
            case "west":
                self._icon = "←"
                self._keyboard_shortcut = "A" if is_wasd_enabled else "ArrowLeft"
            case _:
                self._is_enabled = False
                self._icon = "←"

        # 3. Inject CSS to help make the buttons look good!
        self.inject_css("""
        [class*="st-key-arrow_key_"] button kbd {
            display: none !important;
        }
        [class*="st-key-arrow_key_"] button {
            justify-content: center;
            text-align: center;
        }
        [class*="st-key-arrow_key_"] button:disabled {
            opacity: 0;
        }
        [class*="st-key-arrow_key_"] button > div {
            justify-content: center;
            text-align: center;
        }
        """)

    """
    Render the button itself
    """
    def make(self):
        return Button(self._icon,
                      width=40, 
                      key=f"arrow_key_{self._direction}", 
                      on_click=self._on_select, 
                      args=(self._direction,), 
                      disabled=not self._is_enabled,
                      shortcut=self._keyboard_shortcut)