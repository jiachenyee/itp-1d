from typing import Any, Callable
from views.view import View

class RawView(View):
    """
    Create a streamlit injectable view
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