# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from abc import ABC

import streamlit as st

class View(ABC):
    """
    View template used by every single view.

    Do not use this View directly. This is meant as an interface for other Views to inherit.
    """

    def render(self) -> None:
        """
        Renders the contents of the view using Streamlit.

        Either the make() or render() method must be implemented in a given View.
        """
        self.make().render()

    def make(self) -> 'View':
        """
        Create a `View` for the given view.

        This function should be overwritten if a `View` representation is available, for readability, whenever possible, use make() instead of render().

        Raises:
            NotImplementedError: If neither make() nor render() are implemented.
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