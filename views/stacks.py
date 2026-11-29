# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
import streamlit as st

from views.foundations import *

from collections.abc import Sequence

from streamlit.elements.lib.layout_utils import Width, Gap, VerticalAlignment

class Group(View):
    """
    Create a container wrapper that allows you to supply a key
    
    Think of this as just creating a div.

    It takes in a sequence of views and places it in the div.

    Example:
    ```
    body = Group(key="my_key", contents=[
        Text("hello")
    ])

    body.render()
    ```
    """
    def __init__(self, 
                 contents: Sequence[View], 
                 key: str | None = None, 
                 border: bool | None=None) -> None:
        super().__init__()

        self._key = key
        self._contents = contents
        self._border = border

    def render(self) -> None:
        with st.container(key=self._key, border=self._border):
            for view in self._contents:
                view.render()

class HStack(View):
    """
    Create a horizontal stack view.

    Example:

    The example below creates a bunch of texts, beside one another.

    ```
    body = HStack(gap="xxsmall", contents=[
        Text("here"), 
        Text("are"),
        Text("some"),
        Text("really"),
        Text("really"),
        Text("close"),
        Text("text")
    ])

    body.render()
    ```
    """

    def __init__(self, 
                 contents: Sequence[View], 
                 columns: list[float] | None = None, 
                 gap: Gap = "small", 
                 vertical_alignment: Literal["top", "center", "bottom"] = "top") -> None:
        super().__init__()

        self._columns = columns
        self._contents = contents
        self._gap: Gap = gap
        self._vertical_alignment: Literal["top", "center", "bottom"] = vertical_alignment

    def render(self) -> None:
        if self._columns == None or len(self._columns) == 0:
            with st.container(horizontal=True, gap=self._gap, vertical_alignment=self._vertical_alignment):
                for view in self._contents:
                    view.render()
        else: 
            columns = st.columns(self._columns, gap=self._gap, vertical_alignment=self._vertical_alignment)
            
            for (i, column) in enumerate(columns):
                with column:
                    self._contents[i].render()

class VStack(View):
    """
    Create a vertical stack view

    Example:

    The example below creates a bunch of texts, one atop another.
    ```
    body = VStack(gap="xxlarge", contents=[
        Text("here"), 
        Text("are"),
        Text("some"),
        Text("really"),
        Text("really"),
        Text("far"),
        Text("text")
    ])

    body.render()
    ```
    """
    def __init__(self, contents: Sequence[View], gap: Gap = "small", height: Width = "content") -> None:
        super().__init__()

        self._contents = contents
        self._gap: Gap = gap
        self._height: Width = height

    def render(self) -> None:
        with st.container(horizontal=False, height=self._height, gap=self._gap):
            for view in self._contents:
                view.render()
