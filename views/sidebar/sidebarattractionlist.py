# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View

from views.conditional import *
from views.iteration import *
from views.stacks import *

from views.foundations import Text
from views.sidebar.sidebarattractionbutton import SidebarAttractionButton

from models.attraction import Attraction

from typing import Callable

class SidebarAttractionList(View):
    """
    Create the sidebar attraction list that contains the sidebar attraction buttons.
    
    Also handle an empty state if there are no available options.

    ## Interface
    ```
    if len(search_results) == 0:
        Text: no results for...
    else:
        List of search_results, for each item, use SidebarAttractionView
    ```
    """

    def __init__(self, total_sidebar_height: float, 
                 search_query: str, 
                 selected_attraction: Attraction | None, 
                 search_results: list[Attraction],
                 on_select: Callable[[Attraction, bool], None]) -> None:
        super().__init__()

        self._selected_attraction = selected_attraction
        self._search_query = search_query
        self._search_results = search_results

        self._height = int(total_sidebar_height * (1 if self._selected_attraction == None else 0.3))

        self._on_select = on_select

    def make(self):
        return VStack(gap="xxsmall", height=self._height, contents=[
            If(len(self._search_results) == 0,
               if_true=lambda:Text(f"🔍\n\n**no results for \"{self._search_query}\"**\n\ncheck the spelling or try a new search."),
               if_false=lambda:List(collection=self._search_results, 
                                    transformation=lambda attr : SidebarAttractionButton(attraction=attr, 
                                                                                         selected_attraction=self._selected_attraction,
                                                                                         on_select=self._on_select))
               )
        ])