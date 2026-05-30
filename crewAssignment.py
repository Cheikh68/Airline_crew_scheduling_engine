from entities import crew, duty, flight
from entities.airport import Language
from typing import List

MAX_DAYS_AWAY_FROM_BASE = 4
flight_crew_A320 = []
flight_crew_B738 = []
flight_crew_B77W = []
flight_crew_A359 = []
cabin_crew_english = []
cabin_crew_french = []
cabin_crew_japanese = []
cabin_crew_german = []


def crew_split(crew_list: List[crew.CrewMember]):
    for crew_unit in crew_list:
        if crew_unit.is_flight_crew:
            if crew.PilotRating.A320 in crew_unit.ratings:
                flight_crew_A320.append(crew_unit)
            if crew.PilotRating.B738 in crew_unit.ratings:
                flight_crew_B738.append(crew_unit)
            if crew.PilotRating.B77W in crew_unit.ratings:
                flight_crew_B77W.append(crew_unit)
            if crew.PilotRating.A359 in crew_unit.ratings:
                flight_crew_A359.append(crew_unit)
        else:
            if Language.ENGLISH in crew_unit.languages:
                cabin_crew_english.append(crew_unit)
            if Language.FRENCH in crew_unit.languages:
                cabin_crew_french.append(crew_unit)
            if Language.GERMAN in crew_unit.languages:
                cabin_crew_german.append(crew_unit)
            if Language.JAPANESE in crew_unit.languages:
                cabin_crew_japanese.append(crew_unit)


def get_crew_cost(crew_member: crew.CrewMember, reference_flight: flight.Flight) -> int:
    cost = 0

    # Prefer continuing active duties
    if crew_member.active_duty_flights:
        cost -= 30

    # Penalize opening new duties
    else:
        cost += 20

    # Prioritize least worked hours
    cost += crew_member.total_duty_hours.total_seconds() / 3600

    # Penalize more days away from base
    cost += crew_member.consecutive_days_away * 15

    # Small home-base preference
    if reference_flight.destination == crew_member.base_airport_code:
        cost -= 20

    return cost


def crew_can_operate_flight(crew_member: crew.CrewMember, flight_to_operate: flight.Flight) -> bool:
    if ((crew_member.current_airport_code == flight_to_operate.origin.code) and (
            crew_member.available_from <= flight_to_operate.departure_time_utc) and (
            crew_member.consecutive_days_away < MAX_DAYS_AWAY_FROM_BASE) and (
            crew_member not in flight_to_operate.flight_crew_list and
            crew_member not in flight_to_operate.cabin_crew_list) and
            crew_member.can_operate_flight(flight_to_operate)):
        return True
    else:
        return False


def pick_flight_crew(flight_to_fill: flight.Flight):
    legal_assignments = []
    certified_potential_crew: list[crew.CrewMember] = []

    match flight_to_fill.aircraft_type.required_rating:
        case crew.PilotRating.A320:
            certified_potential_crew = flight_crew_A320
        case crew.PilotRating.B738:
            certified_potential_crew = flight_crew_B738
        case crew.PilotRating.B77W:
            certified_potential_crew = flight_crew_B77W
        case crew.PilotRating.A359:
            certified_potential_crew = flight_crew_A359

    for potential_crew in certified_potential_crew:
        if crew_can_operate_flight(potential_crew, flight_to_fill):
            legal_assignments.append(potential_crew)

    # If NO legal crew
    if not legal_assignments:
        return None

    current_best_crew = legal_assignments[0]
    current_best_cost = get_crew_cost(current_best_crew, flight_to_fill)

    for potential_crew in legal_assignments[1:]:
        potential_crew_cost = get_crew_cost(potential_crew, flight_to_fill)
        if current_best_cost > potential_crew_cost:
            current_best_crew = potential_crew
            current_best_cost = potential_crew_cost

    return current_best_crew


def pick_cabin_crew(flight_to_fill: flight.Flight, crew_list: List[crew.CrewMember]):
    legal_assignments = []

    for potential_crew in crew_list:
        if crew_can_operate_flight(potential_crew, flight_to_fill):
            legal_assignments.append(potential_crew)

    # If NO legal crew
    if not legal_assignments:
        return None

    current_best_crew = legal_assignments[0]
    current_best_cost = get_crew_cost(current_best_crew, flight_to_fill)

    for potential_crew in legal_assignments[1:]:
        potential_crew_cost = get_crew_cost(potential_crew, flight_to_fill)
        if current_best_cost > potential_crew_cost:
            current_best_crew = potential_crew
            current_best_cost = potential_crew_cost

    return current_best_crew


def fill_first_duty_flight(flight_to_fill: flight.Flight, crew_list: List[crew.CrewMember]):
    while len(flight_to_fill.flight_crew_list) < 2:
        result = pick_flight_crew(flight_to_fill)
        if result is None:
            print("First flight, failed to assign flight crew")
            break
        else:
            result.assign_flight(flight_to_fill)
            print(f"Assigning crew {result} ")

    match flight_to_fill.required_language:
        case Language.FRENCH:
            result = pick_cabin_crew(flight_to_fill, cabin_crew_french)
            if result is None:
                print("first flight LANGUAGE cabin crew not found")
            result.assign_flight(flight_to_fill)
        case Language.GERMAN:
            result = pick_cabin_crew(flight_to_fill, cabin_crew_german)
            if result is None:
                print("first flight LANGUAGE cabin crew not found")
            result.assign_flight(flight_to_fill)
        case Language.ENGLISH:
            result = pick_cabin_crew(flight_to_fill, cabin_crew_english)
            if result is None:
                print("first flight LANGUAGE cabin crew not found")
            result.assign_flight(flight_to_fill)
        case Language.JAPANESE:
            result = pick_cabin_crew(flight_to_fill, cabin_crew_japanese)
            if result is None:
                print("first flight LANGUAGE cabin crew not found")
            result.assign_flight(flight_to_fill)

    while len(flight_to_fill.cabin_crew_list) < flight_to_fill.aircraft_type.required_cabin_crew:
        result = pick_cabin_crew(flight_to_fill, crew_list)
        if result is None:
            print("First flight, failed to assign cabin crew")
            break
        else:
            result.assign_flight(flight_to_fill)


def fill_subsequent_duty_flights(flights_to_fill: List[flight.Flight], previous_flight: flight.Flight,
                                 crew_list: List[crew.CrewMember]):
    for subsequent_flight in flights_to_fill:
        # Flight crew
        for flight_crew in previous_flight.flight_crew_list:
            if crew_can_operate_flight(flight_crew, subsequent_flight):
                flight_crew.assign_flight(subsequent_flight)
            else:
                result = pick_flight_crew(subsequent_flight)
                if result is None:
                    print("Subsequent flight, failed to assign flight crew")
                    break
                else:
                    result.assign_flight(subsequent_flight)

        # Cabin crew
        # Identify potential carry-overs
        potential_cabin_crew = []
        for cabin_crew in previous_flight.cabin_crew_list:
            if crew_can_operate_flight(cabin_crew, subsequent_flight):
                potential_cabin_crew.append(cabin_crew)

        # If one of them speaks the required language, add them to the flight's roster
        for cabin_crew in potential_cabin_crew:
            if subsequent_flight.required_language in cabin_crew.languages:
                cabin_crew.assign_flight(subsequent_flight)
                potential_cabin_crew.remove(cabin_crew)
                break

        # If none of them speak the required language, pick one that does
        if len(subsequent_flight.cabin_crew_list) == 0:
            match subsequent_flight.required_language:
                case Language.FRENCH:
                    pick_cabin_crew(subsequent_flight, cabin_crew_french)
                case Language.GERMAN:
                    pick_cabin_crew(subsequent_flight, cabin_crew_german)
                case Language.ENGLISH:
                    pick_cabin_crew(subsequent_flight, cabin_crew_english)
                case Language.JAPANESE:
                    pick_cabin_crew(subsequent_flight, cabin_crew_japanese)

        # Order the potential carry-overs by cost
        potential_cabin_crew.sort(
            key=lambda crew_unit:
            get_crew_cost(
                crew_unit,
                subsequent_flight
            )
        )

        # Fill in the remaining spots with potential crew from previous flight
        # Case 1, not enough cabin crew from previous flight. Case 2, too many cabin crew from previous flight
        while potential_cabin_crew and subsequent_flight.aircraft_type.required_cabin_crew > len(
                subsequent_flight.cabin_crew_list):
            new_crew = potential_cabin_crew.pop(0)
            new_crew.assign_flight(subsequent_flight)

        # If case 1, we need to fill the remaining empty spots
        if subsequent_flight.aircraft_type.required_cabin_crew > len(subsequent_flight.cabin_crew_list):
            while subsequent_flight.aircraft_type.required_cabin_crew > len(subsequent_flight.cabin_crew_list):
                result = pick_cabin_crew(subsequent_flight, crew_list)
                if result is None:
                    print("Subsequent flight, failed to assign cabin crew")
                    break
                else:
                    result.assign_flight(subsequent_flight)

        previous_flight = subsequent_flight


def crew_assignment(crew_list: List[crew.CrewMember], optimized_duties: List[duty.Duty]):
    # Crew split helpers
    crew_split(crew_list)

    for duty_unit in optimized_duties:
        print(f"TRYING DUTY: {[f.flight_id for f in duty_unit.flight_list]}")

        # First flight in duty
        first_flight = duty_unit.flight_list[0]
        previous_flight = first_flight
        fill_first_duty_flight(first_flight, crew_list)

        # Other flights in duty
        fill_subsequent_duty_flights(duty_unit.flight_list[1:], previous_flight, crew_list)

        for flight_unit in duty_unit.flight_list:
            print(f"Flight {flight_unit.flight_id}")
            print(f"Flight crew: {[f.crew_id for f in flight_unit.flight_crew_list]}")
            print(f"Cabin crew: {[f.crew_id for f in flight_unit.cabin_crew_list]}")

        print()
