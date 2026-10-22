from abc import ABC

import streamlit as st

class View(ABC):
    """
    View template used by every single view.
    """

    def render(self) -> None:
        """
        Renders the contents of the view using Streamlit.
        """
        self.make().render()

    def make(self) -> View:
        """
        Should be overwritten if a View representation is available
        """
        raise NotImplementedError("Subclass must implement make() or render()")

    def inject_css(self, css: str) -> None:
        """
        Inject CSS into the project!
        """
        st.html(f"""
                <style>
                {css}
                </style>
                """)