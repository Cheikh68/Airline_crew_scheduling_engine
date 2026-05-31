from datetime import datetime, timedelta, UTC
from zoneinfo import ZoneInfo
from entities.airport import Airport
from entities.aircraft import AircraftType
from entities.enums import AirportCode, Language, PilotRating
from entities.crew import CrewMember
from entities.flight import Flight

# =========================
# Airports
# =========================

YUL = Airport(
    code=AirportCode.YUL,
    timezone=ZoneInfo("America/Toronto"),
    local_language=Language.FRENCH
)

YYZ = Airport(
    code=AirportCode.YYZ,
    timezone=ZoneInfo("America/Toronto"),
    local_language=Language.ENGLISH
)

YVR = Airport(
    code=AirportCode.YVR,
    timezone=ZoneInfo("America/Vancouver"),
    local_language=Language.ENGLISH
)

YYC = Airport(
    code=AirportCode.YYC,
    timezone=ZoneInfo("America/Edmonton"),
    local_language=Language.ENGLISH
)

YEG = Airport(
    code=AirportCode.YEG,
    timezone=ZoneInfo("America/Edmonton"),
    local_language=Language.ENGLISH
)

YOW = Airport(
    code=AirportCode.YOW,
    timezone=ZoneInfo("America/Toronto"),
    local_language=Language.ENGLISH
)

YWG = Airport(
    code=AirportCode.YWG,
    timezone=ZoneInfo("America/Winnipeg"),
    local_language=Language.ENGLISH
)

# =========================
# Aircraft types
# =========================

A320 = AircraftType(
    code="A320",
    seat_capacity=180,
    required_rating=PilotRating.A320,
    turnaround_time=timedelta(minutes=45)
)

B738 = AircraftType(
    code="B738",
    seat_capacity=189,
    required_rating=PilotRating.B738,
    turnaround_time=timedelta(minutes=45)
)

B77W = AircraftType(
    code="B77W",
    seat_capacity=396,
    required_rating=PilotRating.B77W,
    turnaround_time=timedelta(hours=1)
)

A359 = AircraftType(
    code="A359",
    seat_capacity=325,
    required_rating=PilotRating.A359,
    turnaround_time=timedelta(hours=1)
)


# =========================
# Crew loading
# =========================

def load_crew():

    return [

        # =====================
        # Flight crew
        # =====================

        CrewMember(
            crew_id=1,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A320}
        ),

        CrewMember(
            crew_id=2,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A320}
        ),

        CrewMember(
            crew_id=3,
            is_flight_crew=True,
            base_airport_code=AirportCode.YYZ,
            languages=None,
            ratings={PilotRating.B738}
        ),

        CrewMember(
            crew_id=4,
            is_flight_crew=True,
            base_airport_code=AirportCode.YYZ,
            languages=None,
            ratings={PilotRating.B738}
        ),

        CrewMember(
            crew_id=5,
            is_flight_crew=True,
            base_airport_code=AirportCode.YVR,
            languages=None,
            ratings={PilotRating.B77W}
        ),

        CrewMember(
            crew_id=6,
            is_flight_crew=True,
            base_airport_code=AirportCode.YVR,
            languages=None,
            ratings={PilotRating.B77W}
        ),

        CrewMember(
            crew_id=7,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A359}
        ),

        CrewMember(
            crew_id=8,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A359}
        ),

        # Extra mixed flexibility
        CrewMember(
            crew_id=9,
            is_flight_crew=True,
            base_airport_code=AirportCode.YYZ,
            languages=None,
            ratings={PilotRating.A320, PilotRating.B738}
        ),

        CrewMember(
            crew_id=10,
            is_flight_crew=True,
            base_airport_code=AirportCode.YVR,
            languages=None,
            ratings={PilotRating.B738, PilotRating.A359}
        ),

        CrewMember(
            crew_id=11,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A320}
        ),

        CrewMember(
            crew_id=12,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A320}
        ),

        CrewMember(
            crew_id=13,
            is_flight_crew=True,
            base_airport_code=AirportCode.YYZ,
            languages=None,
            ratings={PilotRating.B738}
        ),

        CrewMember(
            crew_id=14,
            is_flight_crew=True,
            base_airport_code=AirportCode.YYZ,
            languages=None,
            ratings={PilotRating.B738}
        ),

        CrewMember(
            crew_id=15,
            is_flight_crew=True,
            base_airport_code=AirportCode.YVR,
            languages=None,
            ratings={PilotRating.B77W}
        ),

        CrewMember(
            crew_id=16,
            is_flight_crew=True,
            base_airport_code=AirportCode.YVR,
            languages=None,
            ratings={PilotRating.B77W}
        ),

        CrewMember(
            crew_id=17,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A359}
        ),

        CrewMember(
            crew_id=18,
            is_flight_crew=True,
            base_airport_code=AirportCode.YUL,
            languages=None,
            ratings={PilotRating.A359}
        ),

        # =====================
        # Cabin crew
        # =====================

        CrewMember(
            crew_id=101,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH, Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=102,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH},
            ratings=None
        ),

        CrewMember(
            crew_id=103,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYZ,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=104,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYZ,
            languages={Language.ENGLISH, Language.GERMAN},
            ratings=None
        ),

        CrewMember(
            crew_id=105,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.ENGLISH, Language.JAPANESE},
            ratings=None
        ),

        CrewMember(
            crew_id=106,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.JAPANESE},
            ratings=None
        ),

        CrewMember(
            crew_id=107,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYC,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=108,
            is_flight_crew=False,
            base_airport_code=AirportCode.YEG,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=109,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH, Language.GERMAN},
            ratings=None
        ),

        CrewMember(
            crew_id=110,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYZ,
            languages={Language.ENGLISH, Language.FRENCH},
            ratings=None
        ),

        CrewMember(
            crew_id=111,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH, Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=112,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH},
            ratings=None
        ),

        CrewMember(
            crew_id=113,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=114,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYZ,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=115,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYZ,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=116,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=117,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=118,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.ENGLISH, Language.JAPANESE},
            ratings=None
        ),

        CrewMember(
            crew_id=119,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYC,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=120,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYC,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=121,
            is_flight_crew=False,
            base_airport_code=AirportCode.YEG,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=122,
            is_flight_crew=False,
            base_airport_code=AirportCode.YEG,
            languages={Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=123,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH},
            ratings=None
        ),

        CrewMember(
            crew_id=124,
            is_flight_crew=False,
            base_airport_code=AirportCode.YUL,
            languages={Language.FRENCH},
            ratings=None
        ),

        CrewMember(
            crew_id=125,
            is_flight_crew=False,
            base_airport_code=AirportCode.YYZ,
            languages={Language.ENGLISH, Language.FRENCH},
            ratings=None
        ),

        CrewMember(
            crew_id=126,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.FRENCH, Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=127,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.FRENCH, Language.ENGLISH},
            ratings=None
        ),

        CrewMember(
            crew_id=128,
            is_flight_crew=False,
            base_airport_code=AirportCode.YVR,
            languages={Language.FRENCH, Language.ENGLISH},
            ratings=None
        ),
    ]


# =========================
# Flight loading
# =========================

def load_flights():

    return [
        Flight(
            flight_id="AC101",
            aircraft_type=A320,
            origin=YUL,
            destination=YYZ,
            departure_time_utc=datetime(
                2026, 6, 1, 11, 0, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 1, 12, 15, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC102",
            aircraft_type=A320,
            origin=YYZ,
            destination=YUL,
            departure_time_utc=datetime(
                2026, 6, 1, 13, 30, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 1, 14, 45, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC201",
            aircraft_type=B738,
            origin=YYZ,
            destination=YYC,
            departure_time_utc=datetime(
                2026, 6, 1, 15, 30, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 1, 19, 0, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC202",
            aircraft_type=B738,
            origin=YYC,
            destination=YVR,
            departure_time_utc=datetime(
                2026, 6, 1, 20, 0, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 1, 21, 30, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC203",
            aircraft_type=B738,
            origin=YVR,
            destination=YYZ,
            departure_time_utc=datetime(
                2026, 6, 2, 0, 0, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 2, 4, 0, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC301",
            aircraft_type=B77W,
            origin=YVR,
            destination=YUL,
            departure_time_utc=datetime(
                2026, 6, 2, 6, 0, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 2, 12, 0, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC302",
            aircraft_type=B77W,
            origin=YUL,
            destination=YVR,
            departure_time_utc=datetime(
                2026, 6, 2, 14, 0, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 2, 20, 0, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC401",
            aircraft_type=A359,
            origin=YUL,
            destination=YOW,
            departure_time_utc=datetime(
                2026, 6, 2, 15, 0, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 2, 16, 0, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC402",
            aircraft_type=A359,
            origin=YOW,
            destination=YWG,
            departure_time_utc=datetime(
                2026, 6, 2, 17, 30, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 2, 20, 0, tzinfo=UTC
            )
        ),

        Flight(
            flight_id="AC403",
            aircraft_type=A359,
            origin=YWG,
            destination=YUL,
            departure_time_utc=datetime(
                2026, 6, 2, 21, 30, tzinfo=UTC
            ),
            arrival_time_utc=datetime(
                2026, 6, 3, 0, 30, tzinfo=UTC
            )
        ),
    ]
