from views.view import View

from typing import Callable

from views.foundations import *
from views.stacks import *

class SidebarTitleView(View):
    """
    Displays the title and dismiss button horizontally

    ## Interface
    ```
    [Text: Title]       [Button: X]
    ```
    """

    def __init__(self, title: str | None, on_dismiss: Callable[[], None] | None) -> None:
        super().__init__()
        self._title = title
        self._on_dismiss = on_dismiss

    def make(self):
        return HStack(columns=[0.8, 0.2], 
                      vertical_alignment="top", 
                      contents=[
                          Text(f"**{self._title}**"),
                          Button(type="tertiary",
                                 icon=":material/close:",
                                 on_click=self._on_dismiss)
        ])