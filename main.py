from data.dataLoader import load_flights, load_crew
from algorithms.dutyGeneration import graph_builder, duty_generator
from algorithms.dutyOptimization import optimize
from algorithms.crewAssignment import crew_assignment


if __name__ == '__main__':
    crew = load_crew()
    flights = load_flights()

    graph = graph_builder(flights)
    legal_duties = duty_generator(graph, flights)

    optimized_duties = optimize(legal_duties, flights)
    crew_assignment(crew, optimized_duties)

    # Printing results
    print(f"Flight list: {[f.flight_id for f in flights]}")
    print(f"Flight crew staff (IDs): {[fc.crew_id for fc in crew if fc.is_flight_crew]}")
    print(f"Cabin crew staff (IDs): {[cc.crew_id for cc in crew if not cc.is_flight_crew]} \n")

    print("Final flight schedule:")
    for flight in flights:
        print(f"Flight {flight.flight_id}: requires 2 flight crew and "
              f"{flight.aircraft_type.required_cabin_crew} cabin crew")
        print(f"Flight crew: {[fc.crew_id for fc in flight.flight_crew_list]}")
        print(f"Cabin crew: {[cc.crew_id for cc in flight.cabin_crew_list]} \n")

    print("Crew schedules:")
    for crew_member in crew:
        print(f"Crew {crew_member.crew_id}")
        i = 1
        for duty in crew_member.completed_duties:
            print(f"Duty {i}: {[f.flight_id for f in duty]}")
            i += 1
        print()
