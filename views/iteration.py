from views.view import View
import streamlit as st

from typing import Callable
from typing import TypeVar, Generic

from views.foundations import *

C = TypeVar('C')

class ForEach(View, Generic[C]):
    def __init__(self, collection: list[C], transformation: Callable[[C], View]) -> None:
        super().__init__()

        self._collection = collection
        self._transformation = transformation

    def render(self) -> None:
        for iterator in self._collection:
            self._transformation(iterator).render()

class List(View, Generic[C]):
    def __init__(self, collection: list[C], 
                 transformation: Callable[[C], View], 
                 gap: Gap | None = None, 
                 height: POSSIBLE_WIDTH | int = "content") -> None:
        super().__init__()

        self._collection = collection
        self._transformation = transformation

        self._gap = gap
        self._height: POSSIBLE_WIDTH | int = height

    def render(self) -> None:
        with st.container(horizontal=False, height=self._height, gap=self._gap):
            for iterator in self._collection:
                self._transformation(iterator).render()