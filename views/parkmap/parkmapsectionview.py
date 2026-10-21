from views.view import View

from models.park import Park
from models.attraction import Attraction

from views.parkmap.parkmapclickhandler import ParkMapClickHandler
from views.parkmap.parkmapview import ParkMapView

from views.stacks import Group

from typing import Callable

class ParkMapSectionView(View):
    def __init__(self, park: Park, on_select: Callable[[Attraction | None], None]) -> None:
        super().__init__()

        self._park = park
        self._on_select = on_select

        self.inject_css("""
        .st-key-park_wrap {
            position: relative;
            width: 470px;
        }
        """)

    def render(self) -> None:
        Group(key="park_wrap", contents=[
            ParkMapView(park=self._park),
            ParkMapClickHandler(park=self._park, 
                                on_select=self._on_select)
        ]).render()

    