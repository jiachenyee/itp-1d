# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View

from typing import Callable

from controllers.park_controller import ParkController

from views.foundations import *
from views.stacks import *

from views.sidebar.sidebartitleview import SidebarTitleView
from views.ratings.ratingsdisplay import RatingsDisplay
from views.queue.queueview import QueueView

from models.attraction import Attraction

class SidebarAttractionDetailView(View):
    """
    Create the attraction detail view for the sidebar. 
    This is the view that shows the details of each attraction when it is selected.

    ## Interface
    ```
    SidebarTitleView: Attraction Name           X
    Text: Attraction Description
    ---
    RatingsDisplay
    QueueView
    ```
    """

    def __init__(self, 
                 total_height: float, 
                 selected_attraction: Attraction | None, 
                 controller: ParkController,
                 on_dismiss: Callable[[], None]) -> None:
        super().__init__()

        self._total_height = total_height
        self._attraction = selected_attraction
        self._on_dismiss = on_dismiss
        self._controller = controller

    def make(self):
        if self._attraction == None: return EmptyView()

        return VStack(height=int(self._total_height * 0.7), 
                      gap="xxsmall", 
                      contents=[
                          SidebarTitleView(self._attraction.get_name(), 
                                           on_dismiss=self._on_dismiss),
                          Text(f"{self._attraction.get_description()}"),
                          Divider(),
                          RatingsDisplay(self._attraction, controller=self._controller),
                          QueueView(self._attraction)
                ])