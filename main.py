from loading import load_flights, load_crew
from generators import graph_builder, duty_generator
from dutyOptimization import optimize
from crewAssignment import crew_assignment


if __name__ == '__main__':
    crew = load_crew()
    flights = load_flights()

    graph = graph_builder(flights)
    legal_duties = duty_generator(graph, flights)

    optimized_duties = optimize(legal_duties, flights)
    crew_assignment(crew, optimized_duties)
