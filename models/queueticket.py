# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from datetime import datetime, timedelta
from typing import Literal

TICKET_STATE = Literal["COMPLETED", "IN PROGRESS", "WAITING"]

class QueueTicket:
    def __init__(self, username: str, serving_time: datetime, completion_time: datetime):
        self._username = username
        self._booking_time = datetime.now()
        self._serving_time = serving_time
        self._completion_time = completion_time

    def get_booking_time(self):
        return self._booking_time

    def get_username(self):
        return self._username

    def get_completion_time(self):
        return self._completion_time

    def get_serving_time(self):
        return self._serving_time

    def get_state(self, relative_time: datetime | None = None) -> TICKET_STATE:
        """
        Get the current state of the ticket
    
        Returns:
            TICKET_STATE: Returns a ticket state
        """
    
        if relative_time == None:
            relative_time = datetime.now()

        if self._completion_time <= relative_time:
            return "COMPLETED"
        elif self._serving_time < relative_time:
            return "IN PROGRESS"
        else:
            return "WAITING"
