from typing import Protocol

import streamlit as st

class View(Protocol):
    """
    Render the contents of the view using Streamlit
    """
    def render(self) -> None:
        pass

    def inject_css(self, css: str) -> None:
        st.html(f"""
                <style>
                {css}
                </style>
                """)