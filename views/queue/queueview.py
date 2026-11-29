# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from models.attraction import Attraction
from models.attractionqueue import AttractionQueue

from views.foundations import *
from views.stacks import *

from views.queue.queuestatusbutton import QueueStatusButton
from views.queue.joinqueuebutton import JoinQueueButton

import streamlit as st

class QueueView(View):
    """
    Create the view to show the queue buttons and information.

    ## Interface
    ```
    ---
    Text: Queue (title)
    Text: There is/are x in queue.

    [Button: Join] [Button: Status]
    ```
    """

    def __init__(self, attraction: Attraction) -> None:
        super().__init__()

        self._attraction = attraction

    def make(self):
        queue: AttractionQueue = self._attraction.get_queue()
        queue_length = len(queue.get_active_tickets())

        return VStack([
            Divider(),
            Text("**queue**"),
            Text(f"there {"are" if queue_length != 1 else "is"} {queue_length} in queue."),
            HStack(gap="xsmall", contents=[
                JoinQueueButton(attraction=self._attraction),
                QueueStatusButton(attraction=self._attraction)
            ])
        ])