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

    for crew_unit in crew:
        print(f"For crew {crew_unit.crew_id}:")
        print(f"Completed duties: {[d for d in crew_unit.completed_duties]}")
        print(f"Ongoing duty: {[d for d in crew_unit.active_duty_flights]}")
        print()
