from views.view import View

from models.park import DIRECTION

from typing import Callable

from views.foundations import *

class JoystickButtonView(View):
    def __init__(self, direction: DIRECTION, is_wasd_enabled: bool, on_select: Callable[[DIRECTION], None]) -> None:
        super().__init__()

        self._is_enabled = True
        self._direction = direction

        self._keyboard_shortcut = None

        self._on_select = on_select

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

    def render(self) -> None:
        Button(self._icon,
               width=40, 
               key=f"arrow_key_{self._direction}", 
               on_click=self._on_select, 
               args=(self._direction,), 
               disabled=not self._is_enabled,
               shortcut=self._keyboard_shortcut).render()