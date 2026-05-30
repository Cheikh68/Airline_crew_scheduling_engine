from dataclasses import dataclass, field
from datetime import timedelta, datetime
from entities.flight import Flight
from entities.airport import Airport


@dataclass
class Duty:
    duty_id: int
    flight_list: list[Flight]

    start_time: datetime = field(init=False)
    end_time: datetime = field(init=False)
    total_duty_time: timedelta = field(init=False)
    total_flight_time: timedelta = field(init=False)
    start_airport: Airport = field(init=False)
    end_airport: Airport = field(init=False)
    flight_legs: int = field(init=False)
    covered_flight_ids: set[str] = field(init=False)

    def __post_init__(self):

        self.start_time = self.flight_list[0].departure_time_utc
        self.end_time = self.flight_list[-1].arrival_time_utc

        self.total_duty_time = (
            self.end_time - self.start_time
        )

        self.total_flight_time = sum(
            (
                f.arrival_time_utc - f.departure_time_utc
                for f in self.flight_list
            ),
            timedelta()
        )

        self.start_airport = self.flight_list[0].origin
        self.end_airport = self.flight_list[-1].destination

        self.flight_legs = len(self.flight_list)

        self.covered_flight_ids = {
            f.flight_id
            for f in self.flight_list
        }

        self.covered_flights = set(self.flight_list)
