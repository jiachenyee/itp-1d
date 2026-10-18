from datetime import datetime, timedelta
from typing import Literal

class AttractionQueue:
    def __init__(self, per_person_wait_time_s):
        self._per_person_wait_time_s = per_person_wait_time_s
        self._queue_tickets: list[QueueTicket] = []
        self._next_available_time = datetime.now()

    def get_tickets(self):
        return self._queue_tickets

    def get_active_tickets(self):
        tickets: list[QueueTicket] = self._queue_tickets.copy()

        while len(tickets) != 0:
            current_ticket = tickets[0]
            if current_ticket.get_state() == "COMPLETED":
                tickets.pop(0)
            else:
                break

        return tickets

    def enqueue(self, name: str):
        now = datetime.now()

        # 1. the serving time will be the max of the next available timeslot and now
        serving_time = max(self._next_available_time, now)

        # 2. the completion time will be calculated
        completion_time = serving_time + timedelta(seconds=self._per_person_wait_time_s)

        # 3. create ticket
        new_ticket = QueueTicket(name, serving_time, completion_time)

        # 4. add the ticket to the array of tickets
        self._queue_tickets.append(new_ticket)

        # 5. set the completion time
        self._next_available_time = completion_time

    def get_wait_time(self):
        if len(self._queue_tickets) == 0: return 0
        
        # 1. get completion time of last item
        completion_time = self._queue_tickets[-1].get_completion_time()

        # 2. get current datetime
        now = datetime.now()

        # 3. get the seconds difference 
        difference = completion_time - now
        seconds_difference = difference.total_seconds()

        # 4. if the seconds difference < 0, it means there's no queue so the wait time is zero
        wait_time = max(0, seconds_difference)

        # 5. round it off and convert it to an int
        output_wait_time = int(round(wait_time))

        return int(round(output_wait_time))

    def get_wait_time_string(self):
        # 1. retrieve wait time
        wait_time = self.get_wait_time()

        wait_time_minutes = wait_time // 60
        wait_time_seconds = wait_time % 60

        return f"{wait_time_minutes}m {wait_time_seconds}s"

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
