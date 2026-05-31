from dataclasses import dataclass, field
from datetime import datetime, timedelta
from entities.aircraft import AircraftType
from entities.airport import Airport
from entities.enums import Language


@dataclass
class Flight:
    flight_id: str
    aircraft_type: AircraftType
    origin: Airport
    destination: Airport
    departure_time_utc: datetime
    arrival_time_utc: datetime

    duration: timedelta = field(init=False)
    required_language: Language = field(init=False)

    def __post_init__(self):
        self.duration = self.arrival_time_utc - self.departure_time_utc
        self.required_language = self.destination.local_language
        self.flight_crew_list = []
        self.cabin_crew_list = []

    def __hash__(self):
        return hash(self.flight_id)

    def __eq__(self, other):
        return isinstance(other, Flight) and self.flight_id == other.flight_id
