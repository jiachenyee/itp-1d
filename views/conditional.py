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

class If(View):
    """
    Conditionally render a view based on a condition.

    Example:
    ```
    x = 10

    body = If(x >= 10,
              if_true: lambda: Text("x is more than 10!"),
              if_false: lambda: Text("x is less than 10!"))

    body.render()
    ```

    Importantly, the views passed in as the `if_true` and `if_false` have to be lambda functions.
      this allows this view to lazily evaluate the view based on the condition. 
      
    Removing the lambda and switching to directly calling the view will result in weird undefined 
      behaviour, especially with code that should not be run accidentally running.
    """
    
    def __init__(self, 
                 condition: bool,
                 if_true: Callable[[], View],
                 if_false: Callable[[], View] | None = None) -> None:
        super().__init__()

        self._target_view = if_true if condition else if_false

    def render(self) -> None:
        if self._target_view != None:
            self._target_view().render()