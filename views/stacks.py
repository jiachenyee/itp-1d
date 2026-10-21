from views.view import View
import streamlit as st

from views.foundations import *

class Group(View):
    def __init__(self, contents: list[View], key: str | None = None) -> None:
        super().__init__()

        self._key = key
        self._contents = contents

    def render(self) -> None:
        with st.container(key=self._key):
            for view in self._contents:
                view.render()

class HStack(View):
    def __init__(self, contents: list[View], columns: list[float] | None = None, gap: Gap | None = None, vertical_alignment: str = "top") -> None:
        super().__init__()

        self._columns = columns
        self._contents = contents
        self._gap = gap
        self._vertical_alignment = vertical_alignment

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
    def __init__(self, contents: list[View], gap: Gap | None = None, height: POSSIBLE_WIDTH | int = "content") -> None:
        super().__init__()

        self._contents = contents
        self._gap = gap
        self._height: POSSIBLE_WIDTH | int = height

    def render(self) -> None:
        with st.container(horizontal=False, height=self._height, gap=self._gap):
            for view in self._contents:
                view.render()
