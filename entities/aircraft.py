from dataclasses import dataclass, field
from datetime import timedelta
from entities.crew import PilotRating
import math


@dataclass
class AircraftType:
    code: str
    seat_capacity: int
    required_rating: PilotRating
    turnaround_time: timedelta

    required_cabin_crew: int = field(init=False)

    def __post_init__(self):
        self.required_cabin_crew = math.ceil(self.seat_capacity / 50)
