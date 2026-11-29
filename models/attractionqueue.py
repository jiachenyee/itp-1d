# +-------------------------------+
# | SC06 - 7                      |
# +-------------------------------+
# | Yee Jia Chen (1011748)        |
# | Ghosh Pratik (1011823)        |
# | Karina Tara Hemanda (1011610) |
# +-------------------------------+

from datetime import datetime, timedelta
from models.queueticket import QueueTicket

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