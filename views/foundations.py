# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from typing import Callable, Literal, Any

from streamlit.elements.lib.layout_utils import Width

import streamlit as st

class Text(View):
    """
    Create a primitive markdown text view

    Example:

    The example below will create two texts -- Hello and World -- with "Hello" sitting 
      above "World", and "World" being bolded.

    ```
    body = VStack([
        Text("Hello"),
        Text("**World**")
    ])

    body.render()
    ```
    """

    def __init__(self, markdown: str) -> None:
        super().__init__()

        self._markdown = markdown

    def render(self) -> None:
        st.write(self._markdown)

class Divider(View):
    """
    Create a primitive divider view
    
    Example:

    The example below creates a divider between two texts. 

    ```
    body = VStack([
        Text("Hello"),
        Divider(),
        Text("World")
    ])

    body.render()
    """

    def __init__(self) -> None:
        super().__init__()

    def render(self) -> None:
        st.divider()

class EmptyView(View):
    """
    Create an empty view. 

    This is useful when a `View` needs to be returned for whatever reason (e.g. an early exit).

    Example: 
    ```
    body = EmptyView()

    body.render()
    ```
    """
    def __init__(self) -> None:
        super().__init__()

    def render(self) -> None:
        pass

class Button(View):
    """
    Create a primitive button view

    Example:
    ```
    ice_cream_eaten = 0

    body = VStack([
        Text(f"{ice_cream_eaten} ice creams eaten!")
        Button("eat ice cream!!", 
               icon: "🍦",
               on_click: ate_ice_cream)
    ])

    def ate_ice_cream():
        ice_cream_eaten += 1

    body.render()
    ```
    """
    def __init__(
        self,
        label: str = "",
        key: str | None = None,
        on_click: Callable[..., None] | None = None,
        type: Literal["primary", "secondary", "tertiary"] = "secondary",
        icon: str | None = None,
        disabled: bool = False,
        use_container_width: bool = False,
        width: Width = "content",
        shortcut: str | None = None,
        args: tuple[Any, ...] = (),
        kwargs: dict[str, Any] | None = None,
    ) -> None:
        super().__init__()

        self._label = label
        self._key = key
        self._on_click = on_click
        self._type: Literal["primary", "secondary", "tertiary"] = type
        self._icon = icon
        self._disabled = disabled
        self._use_container_width = use_container_width
        self._width: Width = width
        self._shortcut = shortcut
        self._args = args
        self._kwargs = kwargs if kwargs is not None else {}

    def render(self) -> None:
        st.button(
            label=self._label,
            key=self._key,
            on_click=self._on_click,
            type=self._type,
            icon=self._icon,
            disabled=self._disabled,
            use_container_width=self._use_container_width,
            width=self._width,
            shortcut=self._shortcut,
            args=self._args,
            kwargs=self._kwargs,
        )