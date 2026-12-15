# A position is (row, column). Counting starts at zero.

def load_map(filename):
    with open(filename, encoding="utf-8-sig") as file:
        grid = file.read().splitlines()

    if not grid or not grid[0]:
        raise ValueError("The map is empty.")

    entrances = []
    for row in range(len(grid)):
        if len(grid[row]) != len(grid[0]):
            raise ValueError("All rows must have the same length.")
        for col in range(len(grid[row])):
            cell = grid[row][col]
            if cell not in "#.~ESRLsrl":
                raise ValueError("Unknown map symbol: " + cell)
            if cell == "E":
                entrances.append((row, col))

    if len(entrances) != 1:
        raise ValueError("The map needs exactly one entrance E.")
    return grid, entrances[0]


def neighbors(grid, position):
    row, col = position
    moves = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
    result = []
    for r, c in moves:
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
            if grid[r][c] in ".~ESRL":
                result.append((r, c))
    return result


def step_cost(grid, position):
    row, col = position
    if grid[row][col] == "~":
        return 3
    return 1


def reachable_slots(grid, start):
    # Visit each road once. Slots are destinations, never shortcuts.
    roads = [start]
    slots = {}
    index = 0
    while index < len(roads):
        current = roads[index]
        index += 1
        for position in neighbors(grid, current):
            row, col = position
            cell = grid[row][col]
            if cell in "SRL":
                slots[position] = cell
            elif position not in roads:
                roads.append(position)
    return slots
