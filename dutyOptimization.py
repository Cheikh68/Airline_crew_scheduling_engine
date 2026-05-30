from entities import flight, duty
from typing import List


def get_flight_to_duties(flight_list, duty_list):
    result = {}
    for current_flight in flight_list:
        result[current_flight] = []
        for current_duty in duty_list:
            if current_flight in current_duty.flight_list:
                result[current_flight].append(current_duty)
    return result


def greedy_duty_selection(flights_to_duties, all_flights):

    uncovered_flights = set(all_flights)
    selected_duties = []

    while uncovered_flights:

        # Pick the hardest uncovered flight
        selected_flight = min(
            uncovered_flights,
            key=lambda f: len(flights_to_duties[f])
        )

        # Only non-overlapping duties allowed
        valid_candidate_duties = [
            duty for duty in flights_to_duties[selected_flight]
            if all(
                flight_unit in uncovered_flights
                for flight_unit in duty.flight_list
            )
        ]

        # No legal duty exists
        if not valid_candidate_duties:
            return None

        # Pick duty covering most uncovered flights
        selected_duty = max(
            valid_candidate_duties,
            key=lambda d: len(d.flight_list)
        )

        selected_duties.append(selected_duty)

        # Remove covered flights
        for flight_unit in selected_duty.flight_list:
            uncovered_flights.remove(flight_unit)

    return selected_duties


def optimize_duty_selection(flights_to_duties, all_flights):

    uncovered_flights = set(all_flights)

    greedy_solution = greedy_duty_selection(
        flights_to_duties,
        all_flights
    )

    if greedy_solution is not None:
        best_solution = greedy_solution
        best_cost = len(greedy_solution)
    else:
        best_solution = None
        best_cost = float("inf")

    def duty_cost(path):

        cost = 1

        # Penalize single-flight duties
        if len(path.flight_list) == 1:
            cost += 5

        return cost

    def backtrack(current_solution, remaining_flights):

        nonlocal best_solution
        nonlocal best_cost

        # Complete partition found
        if not remaining_flights:

            current_cost = sum(
                duty_cost(duty)
                for duty in current_solution
            )

            if current_cost < best_cost:
                best_solution = list(current_solution)
                best_cost = current_cost

            return

        # Branch & bound
        partial_cost = sum(
            duty_cost(duty)
            for duty in current_solution
        )

        if partial_cost >= best_cost:
            return

        # Pick the hardest remaining flight
        selected_flight = min(
            remaining_flights,
            key=lambda f: len(flights_to_duties[f])
        )

        # Reject overlapping duties
        valid_candidate_duties = [
            duty for duty in flights_to_duties[selected_flight]
            if all(
                flight_unit in remaining_flights
                for flight_unit in duty.flight_list
            )
        ]

        # Try the best duties first
        candidate_duties = sorted(
            valid_candidate_duties,
            key=lambda d: len(d.flight_list),
            reverse=True
        )

        for duty_unit in candidate_duties:

            covered_flights = set(duty_unit.flight_list)

            current_solution.append(duty_unit)

            backtrack(
                current_solution,
                remaining_flights - covered_flights
            )

            current_solution.pop()

    backtrack([], uncovered_flights)

    return best_solution


def optimize(duties: List[duty.Duty], flights: List[flight.Flight]):
    flight_to_duties = get_flight_to_duties(flights, duties)
    selected_duties = optimize_duty_selection(flight_to_duties, flights)
    return selected_duties
