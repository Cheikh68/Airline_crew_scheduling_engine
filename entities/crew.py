from dataclasses import dataclass, field
from datetime import datetime, timedelta, UTC
from enum import Enum
from entities.airport import AirportCode, Language


REQUIRED_REST_BETWEEN_DUTIES = timedelta(hours=3)
MAX_DUTY_TIME = timedelta(hours=14)
MAX_CONNECTION = timedelta(hours=3)
MAX_LEGS = 6


class PilotRating(Enum):
    A320 = "A320"
    B738 = "B738"
    B77W = "B77W"
    A359 = "A359"


@dataclass
class CrewMember:
    crew_id: int
    is_flight_crew: bool
    base_airport_code: AirportCode
    languages: set[Language] | None     # None = irrelevant for flight crews
    ratings: set[PilotRating] | None    # None = irrelevant for cabin crews

    # Dynamic state
    current_airport_code: AirportCode = field(init=False)
    active_duty_flights: list["Flight"] = field(init=False)
    completed_duties: list[list["Flight"]] = field(init=False)
    available_from: datetime = field(init=False)
    consecutive_days_away: int = field(init=False)
    total_duty_hours: timedelta = field(init=False)

    def __post_init__(self):
        self.current_airport_code = self.base_airport_code
        self.active_duty_flights = []
        self.completed_duties = []
        self.available_from = datetime.min.replace(tzinfo=UTC)
        self.consecutive_days_away = 0
        self.total_duty_hours = timedelta()

    def can_continue_duty(self, next_flight):
        if not self.active_duty_flights:
            return True

        last_flight = self.active_duty_flights[-1]

        projected_legs = (
                len(self.active_duty_flights) + 1
        )

        projected_connection = (
                next_flight.departure_time_utc
                - last_flight.arrival_time_utc
        )

        projected_duty_time = (
                next_flight.arrival_time_utc
                - self.active_duty_flights[0].departure_time_utc
        )

        return (
                projected_legs <= MAX_LEGS
                and
                projected_connection <= MAX_CONNECTION
                and
                projected_duty_time <= MAX_DUTY_TIME
        )

    def can_operate_flight(self, flight):
        if self.can_continue_duty(flight):

            return (
                    self.available_from
                    <= flight.departure_time_utc
            )

        else:

            hypothetical_available = (
                    self.active_duty_flights[-1]
                    .arrival_time_utc
                    + REQUIRED_REST_BETWEEN_DUTIES
            )

            return (
                    hypothetical_available
                    <= flight.departure_time_utc
            )

    def close_current_duty(self):
        if not self.active_duty_flights:
            return

        completed_duty = list(
            self.active_duty_flights
        )

        self.completed_duties.append(
            completed_duty
        )

        duty_end = (
            completed_duty[-1].arrival_time_utc
            + completed_duty[-1].aircraft_type.turnaround_time
        )

        self.available_from = (
                duty_end
                + REQUIRED_REST_BETWEEN_DUTIES
        )

        self.total_duty_hours += (
                duty_end
                - completed_duty[0].departure_time_utc
        )

        self.active_duty_flights.clear()

    def assign_flight(self, flight):
        # Duty break required
        if not self.can_continue_duty(flight):
            self.close_current_duty()

        self.active_duty_flights.append(flight)
        if self.is_flight_crew:
            flight.flight_crew_list.append(self)
        else:
            flight.cabin_crew_list.append(self)

        self.available_from = (
                flight.arrival_time_utc
                + flight.aircraft_type.turnaround_time
        )

        self.current_airport_code = flight.destination.code

        if flight.destination.code == self.base_airport_code:
            self.consecutive_days_away = 0
        else:
            self.consecutive_days_away += 1
