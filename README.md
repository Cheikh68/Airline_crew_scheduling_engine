# Airline Crew Scheduling & Duty Optimization

A Python project that models airline flight operations, generates legal crew duties, optimizes duty coverage, and assigns crews to flights while respecting operational constraints.

---

## Overview

This project simulates a simplified airline crew scheduling system inspired by real-world airline operations.

Given a set of flights, airports, aircraft types, and crew members, the system:

1. Builds a flight connection graph
2. Generates all feasible flight sequences
3. Selects an optimized set of sequences covering every flight
4. Uses those sequences as assignment guides
5. Assigns flight crews and cabin crews while respecting operational constraints
6. Produces the actual crew duties that emerge from the assignment process

A key distinction is that the generated and optimized duties are **not final crew duties**.

Instead, they represent legal flight sequences that can be used to cover the flight schedule. During crew assignment, actual crew schedules are constructed dynamically based on qualifications, availability, positioning, language requirements, and duty legality.

This mirrors a common separation found in large scheduling problems:

* Coverage planning determines how flights can be grouped.
* Resource assignment determines which specific crews operate them.

---

## Features

### Flight Graph Generation

Flights are represented as nodes in a directed graph.

A connection is created when:

* The arrival airport of one flight matches the departure airport of another
* Connection time is within operational limits
* The resulting sequence remains duty-feasible

This graph forms the foundation for duty generation.

---

### Duty Generation

The system generates all legal flight sequences using graph traversal.

These generated duties should be viewed as **candidate coverage duties**, not finalized crew schedules.

A generated duty represents a coherent sequence of connected flights that could potentially be operated by a single crew under the duty legality rules.

Constraints include:

* Maximum number of flight legs
* Maximum connection time
* Maximum duty duration

Examples:

```text
AC101 → AC102
```

```text
AC201 → AC202 → AC203
```

These sequences serve two purposes:

1. They identify legal flight connections.
2. They provide building blocks for the optimization stage.

At this stage, no specific crew members have been assigned.

---

### Duty Optimization

After generating all feasible flight sequences, the system selects a subset that covers every flight.

The objective is:

* Cover every flight
* Use as few generated duties as possible

It is important to note that these optimized duties are still coverage constructs, not actual crew schedules.

They represent efficient flight groupings that will later guide crew assignment.

Implemented approaches:

#### Greedy Set Cover

Repeatedly selects the duty covering the largest number of uncovered flights.

Advantages:

* Fast
* Simple
* Produces good solutions

#### Greedy + Backtracking

An enhanced approach that:

* Starts from a greedy solution
* Explores alternatives
* Attempts to reduce total duty count

This demonstrates how exact search techniques can improve heuristic solutions.

---

### Crew Assignment

After flight sequences are selected, crews are assigned.

The assignment process supports:

#### Flight Crew Assignment

Pilots must:

* Hold the required aircraft rating
* Be located at the departure airport
* Be available before departure
* Respect duty limitations

Supported aircraft ratings:

* A320
* B738
* B77W
* A359

---

#### Cabin Crew Assignment

Cabin crew must:

* Be available
* Be positioned at the correct airport
* Meet language requirements

Language support:

* English
* French
* German
* Japanese

---

### Cost-Based Crew Selection

When multiple legal crew members are available, a cost function determines the preferred assignment.

Factors include:

* Existing active duties
* Total duty hours
* Days away from base
* Returning crew toward home base

This helps create more realistic crew utilization patterns.

---

## Project Structure

```text
crew_scheduler/
│
├── main.py
│
├── config.py
│
├── data/
|   ├── _init_.py
│   └── data_loader.py
│
├── entities/
|   ├── _init_.py
│   ├── enums.py
│   ├── airport.py
│   ├── aircraft.py
│   ├── flight.py
│   ├── crew.py
│   └── duty.py
│
├── algorithms/
│   ├── duty_generation.py
│   ├── duty_optimization.py
│   └── crew_assignment.py
```

---

## Core Data Models

### Airport

Represents:

* Airport code
* Time zone
* Local language

### Aircraft Type

Represents:

* Aircraft code
* Seat capacity
* Pilot rating requirements
* Turnaround time

### Flight

Represents:

* Flight number
* Origin airport
* Destination airport
* Departure time
* Arrival time
* Assigned crew

### Crew Member

Represents:

* Crew ID
* Base airport
* Qualifications
* Current location
* Duty history
* Availability

### Duty

Represents a legal sequence of flights that can be operated by the same crew.

---

## Operational Constraints

The scheduler enforces:

### Duty Constraints

* Maximum duty time
* Maximum connection time
* Maximum number of legs

### Crew Constraints

* Aircraft qualification requirements
* Airport positioning requirements
* Minimum rest periods
* Availability windows
* Maximum days away from base

### Language Constraints

Flights may require cabin crew members who speak a specific language.

The assignment algorithm guarantees that at least one cabin crew member satisfies the flight's language requirement.

---

## Example Workflow

```text
Load Flights
      ↓
Build Flight Graph
      ↓
Generate Candidate Duties
      ↓
Optimize Flight Coverage
      ↓
Select Coverage Duties
      ↓
Assign Flight Crew
      ↓
Assign Cabin Crew
      ↓
Construct Actual Crew Duties
      ↓
Final Schedule
```

## Algorithms & Concepts Demonstrated

This project showcases several important optimization and operations research concepts:

* Graph Theory
* Directed Graph Traversal
* Duty Construction
* Greedy Optimization
* Set Cover Approximation
* Backtracking Search
* Constraint Satisfaction
* Resource Allocation
* Scheduling
* Cost-Based Decision Making

---

## Future Improvements

Potential extensions include:

* Deadheading crews
* Reserve crew pools
* Multi-day duties
* International operations
* Pairing optimization
* Integer Programming formulations
* Column Generation
* Network Flow models
* Crew recovery after disruptions
* Fatigue modeling
* GUI visualization of schedules

---

## Technologies

* Python 3
* Dataclasses
* Enums
* Graph-based algorithms
* Greedy optimization
* Backtracking search

---

## Educational Purpose

This project was developed to explore real-world airline scheduling problems and gain experience with:

* Operations Research
* Scheduling Algorithms
* Optimization Techniques
* Constraint-Based Planning
* Software Design in Python

Although simplified compared to commercial airline crew management systems, the project demonstrates many of the core ideas used in real airline scheduling software.

---

## Example Output

```text
Flight list: ['AC101', 'AC102', 'AC201', 'AC202', 'AC203', 'AC301', 'AC302', 'AC401', 'AC402', 'AC403']
Flight crew staff (IDs): [1, 2, 3, 4, 5, 6, 7, 8]
Cabin crew staff (IDs): [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119] 

Final flight schedule:
Flight AC101: requires 2 flight crew and 4 cabin crew
Flight crew: [1, 2]
Cabin crew: [101, 102, 107, 109] 

Flight AC102: requires 2 flight crew and 4 cabin crew
Flight crew: [1, 2]
Cabin crew: [101, 102, 107, 109] 

Flight AC201: requires 2 flight crew and 4 cabin crew
Flight crew: [3, 4]
Cabin crew: [103, 104, 108, 112] 

Flight AC202: requires 2 flight crew and 4 cabin crew
Flight crew: [3, 4]
Cabin crew: [103, 104, 108, 112] 

Flight AC203: requires 2 flight crew and 4 cabin crew
Flight crew: [3, 4]
Cabin crew: [103, 104, 108, 112] 

Flight AC301: requires 2 flight crew and 8 cabin crew
Flight crew: [5, 6]
Cabin crew: [117, 105, 106, 113, 114, 115, 118, 119] 

Flight AC302: requires 2 flight crew and 8 cabin crew
Flight crew: [5, 6]
Cabin crew: [117, 105, 106, 113, 114, 115, 118, 119] 

Flight AC401: requires 2 flight crew and 7 cabin crew
Flight crew: [7, 8]
Cabin crew: [101, 102, 107, 109, 110, 111, 116] 

Flight AC402: requires 2 flight crew and 7 cabin crew
Flight crew: [7, 8]
Cabin crew: [101, 110, 111, 116, 102, 107, 109] 

Flight AC403: requires 2 flight crew and 7 cabin crew
Flight crew: [7, 8]
Cabin crew: [101, 110, 111, 116, 102, 107, 109] 

Crew schedules:
Crew 1
Duty 1: ['AC101', 'AC102']

Crew 2
Duty 1: ['AC101', 'AC102']

Crew 3
Duty 1: ['AC201', 'AC202', 'AC203']

Crew 4
Duty 1: ['AC201', 'AC202', 'AC203']

Crew 5
Duty 1: ['AC301', 'AC302']

Crew 6
Duty 1: ['AC301', 'AC302']

Crew 7
Duty 1: ['AC401', 'AC402', 'AC403']

Crew 8
Duty 1: ['AC401', 'AC402', 'AC403']

Crew 101
Duty 1: ['AC101', 'AC102']
Duty 2: ['AC401', 'AC402', 'AC403']

Crew 102
Duty 1: ['AC101', 'AC102']
Duty 2: ['AC401', 'AC402', 'AC403']

Crew 103
Duty 1: ['AC201', 'AC202', 'AC203']

Crew 104
Duty 1: ['AC201', 'AC202', 'AC203']

Crew 105
Duty 1: ['AC301', 'AC302']

Crew 106
Duty 1: ['AC301', 'AC302']

Crew 107
Duty 1: ['AC101', 'AC102']
Duty 2: ['AC401', 'AC402', 'AC403']

Crew 108
Duty 1: ['AC201', 'AC202', 'AC203']

Crew 109
Duty 1: ['AC101', 'AC102']
Duty 2: ['AC401', 'AC402', 'AC403']

Crew 110
Duty 1: ['AC401', 'AC402', 'AC403']

Crew 111
Duty 1: ['AC401', 'AC402', 'AC403']

Crew 112
Duty 1: ['AC201', 'AC202', 'AC203']

Crew 113
Duty 1: ['AC301', 'AC302']

Crew 114
Duty 1: ['AC301', 'AC302']

Crew 115
Duty 1: ['AC301', 'AC302']

Crew 116
Duty 1: ['AC401', 'AC402', 'AC403']

Crew 117
Duty 1: ['AC301', 'AC302']

Crew 118
Duty 1: ['AC301', 'AC302']

Crew 119
Duty 1: ['AC301', 'AC302']
```

---

