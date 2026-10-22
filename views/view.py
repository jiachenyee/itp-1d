from abc import ABC

import streamlit as st

class View(ABC):
    """
    Render the contents of the view using Streamlit
    """
    def render(self) -> None:
        self.make().render()

    def make(self) -> View:
        raise NotImplementedError("Subclass must implement make() or render()")

    def inject_css(self, css: str) -> None:
        st.html(f"""
                <style>
                {css}
                </style>
                """)