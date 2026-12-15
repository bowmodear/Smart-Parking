from src.parking_lot import neighbors, step_cost


def manhattan(position, goal):
    row, col = position
    goal_row, goal_col = goal
    return abs(row - goal_row) + abs(col - goal_col)


def a_star(grid, start, goal):
    # Each frontier item stores (f, g, position, path).
    frontier = [(manhattan(start, goal), 0, start, [start])]
    reached = {start: 0}
    steps = []

    while frontier:
        best = min(frontier)   # f comes first, so the smallest f wins
        frontier.remove(best)
        f, g, current, path = best

        if g > reached[current]:
            continue  # We already found a cheaper way here.
        if current == goal:
            return path, g, steps

        # Remember what changed so the GUI can replay the search.
        added = []
        for child in neighbors(grid, current):
            row, col = child
            if grid[row][col] in "SRL" and child != goal:
                continue

            new_g = g + step_cost(grid, child)
            if child not in reached or new_g < reached[child]:
                reached[child] = new_g
                new_f = new_g + manhattan(child, goal)
                frontier.append((new_f, new_g, child, path + [child]))
                added.append(child)

        steps.append((current, added))

    return [], None, steps
