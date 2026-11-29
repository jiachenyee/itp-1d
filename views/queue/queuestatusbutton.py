# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from views.view import View
from models.attraction import Attraction
from models.attractionqueue import QueueTicket

from views.foundations import *
from views.stacks import *
from views.iteration import *
from views.conditional import *

import streamlit as st

class QueueStatusButton(View):
    """
    Creates the queue status button, along with the queue status popup.
    """
    def __init__(self, attraction: Attraction) -> None:
        super().__init__()

        self._attraction = attraction

    def render(self) -> None:
        if st.button("status"):
            self.show_queue_status_popup()

    @st.dialog("Queue Status")
    def show_queue_status_popup(self):
        """
        Create the popup to show the queue status on screen.
        """

        # 1. get the queue from the attraction
        queue = self._attraction.get_queue()

        # 2. create a header with the title the display the queue's estimated wait time
        Text(f"""
            ### {self._attraction.get_name()}
            estimated wait time: {queue.get_wait_time_string()}
            """).render()

        # 3. extract the tickets, use copy it because this function mutates the tickets to 
        #    render it, but we dont want to mutate the underlying array within AttractionQueue
        tickets = queue.get_active_tickets().copy()

        # 4. show empty state if there are no tickets
        if len(tickets) == 0:
            Text("looks like there's no one in line.").render()
        else:
            # 5.1. otherwise, if there are tickets in progress, show in a different section
            If(tickets[0].get_state() == "IN PROGRESS", 
               lambda: VStack([
                   Text("🟢 currently being served"),
                   self._create_ticket_row(tickets[0])
               ])
            ).render()

            # 5.2. remove first item to render the remaining items
            tickets.pop(0)

            # 5.3. then show the other tickets waiting in line here
            If(len(tickets) != 0, 
               lambda: VStack([
                   Text("🟡 waiting in line"),
                   List(tickets, transformation=lambda ticket: self._create_ticket_row(ticket))
               ])
            ).render()

        # 6. Create a done button to dismiss this
        if st.button("done"):
            st.rerun()

    def _create_ticket_row(self, ticket: QueueTicket) -> View:
        """
        Create each individual row for the queue ticket details
        """

        completion_time = ticket.get_completion_time().strftime("%I:%M:%S %p")
        serving_time = ticket.get_serving_time().strftime("%I:%M:%S %p")

        return Group(border=True, contents=[
            Text(f"**{ticket.get_username()}**\n\nfrom {serving_time} - {completion_time}")
        ])