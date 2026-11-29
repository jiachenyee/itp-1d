# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
import streamlit as st

from typing import Callable
from typing import TypeVar, Generic

from views.foundations import *

from streamlit.elements.lib.layout_utils import Height, Gap

C = TypeVar('C')

class ForEach(View, Generic[C]):
    """
    Create a ForEach that iterates through a list and transforms it.

    Example:

    This example displays a list of fruits within a HStack. 
    ```
    fruits = [🍎, 🍌, 🍊]

    body = HStack([
        ForEach(fruits, transformation: lambda fruit: Text(fruit))
    ])

    body.render()
    ```
    """

    def __init__(self, collection: list[C], transformation: Callable[[C], View]) -> None:
        super().__init__()

        self._collection = collection
        self._transformation = transformation

    def render(self) -> None:
        for iterator in self._collection:
            self._transformation(iterator).render()

class List(View, Generic[C]):
    """
    Create a List view that iterates through a list and transforms it, white keeping it within a scrollable container

    Example:

    This example displays a list of fruits within the List, with each fruit on a different row.
    ```
    fruits = [🍎, 🍌, 🍊]

    body = List(fruits, 
                transformation: lambda fruit: Text(fruit))

    body.render()
    ```
    """
    
    def __init__(self, collection: list[C], 
                 transformation: Callable[[C], View], 
                 gap: Gap = "small", 
                 height: Height = "content") -> None:
        super().__init__()

        self._collection = collection
        self._transformation = transformation

        self._gap: Gap = gap
        self._height: Height = height

    def render(self) -> None:
        with st.container(horizontal=False, height=self._height, gap=self._gap):
            for iterator in self._collection:
                self._transformation(iterator).render()