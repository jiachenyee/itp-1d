from views.view import View
from typing import Callable, Literal, Any

import streamlit as st

BUTTON_TYPE = Literal["primary", "secondary", "tertiary"]
POSSIBLE_WIDTH = Literal["content", "stretch"]

class Text(View):
    def __init__(self, markdown: str) -> None:
        super().__init__()

        self._markdown = markdown

    def render(self) -> None:
        st.write(self._markdown)

class Divider(View):
    def __init__(self) -> None:
        super().__init__()

    def render(self) -> None:
        st.divider()

class Button(View):
    def __init__(
        self,
        label: str = "",
        key: str | None = None,
        on_click: Callable[..., None] | None = None,
        type: BUTTON_TYPE = "secondary",
        icon: str | None = None,
        disabled: bool = False,
        use_container_width: bool = False,
        width: POSSIBLE_WIDTH | int = "content",
        shortcut: str | None = None,
        args: tuple[Any, ...] = (),
        kwargs: dict[str, Any] | None = None,
    ) -> None:
        super().__init__()

        self._label = label
        self._key = key
        self._on_click = on_click
        self._type = type
        self._icon = icon
        self._disabled = disabled
        self._use_container_width = use_container_width
        self._width = width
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