from views.view import View
import streamlit as st

from typing import Callable

class Conditional(View):
    """
    Conditionally render a view based on a condition.
    """
    
    def __init__(self, 
                 condition: bool,
                 if_true: Callable[[], View],
                 if_false: Callable[[], View] | None = None) -> None:
        super().__init__()

        self._target_view = if_true if condition else if_false

    def render(self) -> None:
        if self._target_view != None:
            self._target_view().render()