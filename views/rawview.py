# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from typing import Any, Callable
from views.view import View

class RawView(View):
    """
    Create a streamlit injectable view

    The primary purpose of this view is to allow non-bridged 
      views to work nicely within existing stack views, conditional rendering, etc.

    Example:
    ```
    body = VStack([
        Text("Hello from a bridged view!"),
        RawView(st.write, "Hello from a raw streamlit view!"),
        Text("Look! With RawView, they can happily coexist!!")
    ])

    body.render()
    ```
    """

    def __init__(self,
                 component: Callable[..., Any],
                 *args: Any,
                 **kwargs: Any
                 ) -> None:
        
        super().__init__()

        self._component = component
        self._args = args
        self._kwargs = kwargs

    def render(self) -> None:
        self._component(*self._args, **self._kwargs)