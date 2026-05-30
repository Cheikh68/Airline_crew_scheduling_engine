from collections import defaultdict
from datetime import timedelta
from entities.duty import Duty
from entities.flight import Flight

MAX_DUTY_TIME = timedelta(hours=14)
MAX_CONNECTION = timedelta(hours=3)
MAX_LEGS = 6


def graph_builder(flight_list: list[Flight]) -> dict[Flight, list[Flight]]:

    graph = defaultdict(list)

    for current_flight in flight_list:

        graph[current_flight] = []

        for next_flight in flight_list:

            if current_flight == next_flight:
                continue

            # Airports must connect
            if current_flight.destination != next_flight.origin:
                continue

            minimum_connection_time = (
                current_flight.arrival_time_utc
                +
                current_flight.aircraft_type.turnaround_time
            )

            # Connection must be legal
            if minimum_connection_time <= next_flight.departure_time_utc:

                graph[current_flight].append(next_flight)

    return dict(graph)


def duty_generator(flight_graph: dict[Flight, list[Flight]], flight_list: list[Flight]) -> list[Duty]:

    generated_duties = []

    duty_id_counter = 0

    def is_valid_connection(
        previous_flight: Flight,
        next_flight: Flight
    ) -> bool:

        connection_time = (
            next_flight.departure_time_utc
            -
            previous_flight.arrival_time_utc
        )

        return (
            connection_time <= MAX_CONNECTION
        )

    def duty_backtrack(path: list[Flight]):

        nonlocal duty_id_counter

        last_flight = path[-1]
        first_flight = path[0]

        duty_time = (
            last_flight.arrival_time_utc
            -
            first_flight.departure_time_utc
        )

        flight_legs = len(path)

        # Store valid duty
        generated_duty = Duty(
            duty_id=duty_id_counter,
            flight_list=list(path)
        )
        generated_duties.append(generated_duty)
        duty_id_counter += 1

        # Stop expansion
        if (
            duty_time >= MAX_DUTY_TIME
            or
            flight_legs >= MAX_LEGS
        ):
            return

        for next_flight in flight_graph[last_flight]:

            # Prevent cycles
            if next_flight in path:
                continue

            # Connection legality
            if not is_valid_connection(
                last_flight,
                next_flight
            ):
                continue

            path.append(next_flight)

            duty_backtrack(path)

            path.pop()

    for start_flight in flight_list:

        duty_backtrack([start_flight])

    return generated_duties
