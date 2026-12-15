import argparse

from src.parking_lot import load_map, reachable_slots
from src.csp import ALLOWED_SLOTS, assign_slots
from src.search import a_star


def read_cars(text):
    cars = []
    for part in text.split(","):
        name, number = part.split("=")
        name = name.strip()
        count = int(number)
        if name not in ALLOWED_SLOTS or count < 0:
            raise ValueError("Use normal, disabled or large with a non-negative count.")
        cars.extend([name] * count)
    if not cars:
        raise ValueError("Enter at least one car.")
    return cars


def plan_batch(grid, start, slots, cars):
    assignment, stats = assign_slots(cars, slots)
    trips = []
    if assignment is not None:
        for car in range(len(cars)):
            goal = assignment[car]
            path, cost, steps = a_star(grid, start, goal)
            trips.append((cars[car], path, cost, steps))
    return trips, stats["backtracks"]


def single_trip(grid, start, slots, target, types):
    # The optional --target and --types demos run A* on its own.
    best = None
    for goal in slots:
        if target is not None and goal != tuple(target):
            continue
        if types is not None and slots[goal] not in types:
            continue
        path, cost, steps = a_star(grid, start, goal)
        if best is None or cost < best[2]:
            best = ("demo", path, cost, steps)
    if best is None:
        return []
    return [best]


def print_path(grid, path):
    for row in range(len(grid)):
        line = ""
        for col in range(len(grid[row])):
            if (row, col) in path[1:-1]:
                line += "*"
            else:
                line += grid[row][col]
        print(line)


def main():
    parser = argparse.ArgumentParser(description="Smart Parking - CS313")
    parser.add_argument("map", nargs="?", default="maps/lot1.txt")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--cars", default="normal=8,disabled=1,large=3")
    mode.add_argument("--types", help="Find the cheapest slot of these types, e.g. SL")
    mode.add_argument("--target", nargs=2, type=int, metavar=("ROW", "COL"))
    parser.add_argument("--paths", action="store_true")
    parser.add_argument("--gui", action="store_true")
    args = parser.parse_args()

    try:
        grid, start = load_map(args.map)
        slots = reachable_slots(grid, start)
        if args.target is not None or args.types is not None:
            trips = single_trip(grid, start, slots, args.target, args.types)
            backtracks = 0
        else:
            cars = read_cars(args.cars)
            trips, backtracks = plan_batch(grid, start, slots, cars)
        status = "READY" if trips else "NO SOLUTION"
    except (OSError, ValueError) as error:
        parser.error(str(error))
    except RuntimeError:
        trips = []
        backtracks = 0
        status = "SEARCH LIMIT REACHED"

    if not trips:
        print(status)
    for number, trip in enumerate(trips, 1):
        name, path, cost, steps = trip
        destination = path[-1]
        print(f"Car {number} ({name}) -> {slots[destination]} {destination}")
        if args.paths:
            print_path(grid, path)

    if args.gui:
        from src.gui import run
        run(grid, trips, backtracks, status)


if __name__ == "__main__":
    main()
