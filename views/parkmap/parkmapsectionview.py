# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View

from models.park import Park
from models.attraction import Attraction

from views.parkmap.parkmapclickhandler import ParkMapClickHandler
from views.parkmap.parkmapview import ParkMapView

from views.stacks import Group

from typing import Callable
from controllers.park_controller import ParkController

class ParkMapSectionView(View):
    """
    Create the Park Section that contains both the ParkMapView and the ParkMapClickHandler which sits on top.

    This serves as a wrapper for the entire Park Map.
    """
    def __init__(
        self,
        park: Park,
        controller: ParkController,
        on_select: Callable[[Attraction | None], None],
    ) -> None:
        super().__init__()

        self._park = park
        self._controller = controller
        self._on_select = on_select

        self.inject_css("""
        .st-key-park_wrap {
            position: relative;
            width: 470px;
        }
        """)

    def make(self):
        return Group(key="park_wrap", contents=[
            ParkMapView(park=self._park, controller=self._controller),
            ParkMapClickHandler(park=self._park, 
                                on_select=self._on_select)
        ])

    
