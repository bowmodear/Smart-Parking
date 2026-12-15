import pygame

WHITE = "#F2F6FF"
GRAY = "#A8B9D4"
BLUE = "#245595"
ORANGE = "#ED9339"
RED = "#FF5468"
CYAN = "#67DCF5"
COLORS = {"S": CYAN, "R": "#C59AFF", "L": "#FFCB70"}
fonts = {}


def label(screen, message, x, y, size=17, color=WHITE, bold=False):
    if (size, bold) not in fonts:
        fonts[size, bold] = pygame.font.SysFont("segoeui", size, bold)
    font = fonts[size, bold]
    image = font.render(str(message), True, color)
    screen.blit(image, (x, y))


def draw_car(screen, x, y, color):
    # Top view of a car, centred on (x, y).
    pygame.draw.rect(screen, "#081329", (x-12, y-16, 24, 33), 0, 7)
    pygame.draw.rect(screen, color, (x-10, y-15, 20, 30), 0, 6)
    pygame.draw.rect(screen, "#193453", (x-8, y-9, 16, 7), 0, 3)
    pygame.draw.rect(screen, "#193453", (x-7, y+6, 14, 4), 0, 2)
    for light in [x-6, x+6]:
        pygame.draw.circle(screen, WHITE, (light, y-12), 2)


def center(position, size):
    row, col = position
    return 24 + col * size + size // 2, 87 + row * size + size // 2


def draw_map(screen, grid, trips, car, frame):
    size = min(798 // len(grid[0]), 462 // len(grid))
    reserved = []
    for name, path, cost, steps in trips:
        reserved.append(path[-1])

    # Replay the search up to this frame. Blue replaces orange on expansion.
    paint = {}
    if car < len(trips):
        name, path, cost, steps = trips[car]
        for current, added in steps[:frame]:
            paint[current] = BLUE
            for child in added:
                paint[child] = ORANGE
        if frame >= len(steps):
            paint[path[-1]] = "#14253E"

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            position = (row, col)
            cell = grid[row][col]
            x, y = center(position, size)
            rect = (x - size//2, y - size//2, size-2, size-2)
            color = paint.get(position, "#263855")
            if cell == "#":
                color = "#131F35"
            if cell == "E":
                color = "#107490"
            pygame.draw.rect(screen, color, rect, 0, 4)

            if cell in "SRLE":
                ink = COLORS.get(cell, WHITE)
                if color == ORANGE:
                    ink = "#0A1325"
                label(screen, cell, x-6, y-13, 18, ink, True)
            if cell == "~":
                for offset in [-8, 0, 8]:
                    pygame.draw.line(screen, "#FFCE71", (x+offset-3, y+7),
                                     (x+offset+3, y-7), 4)
            if position in reserved:
                pygame.draw.rect(screen, COLORS[cell], rect, 2, 4)
            if position in reserved[:car]:
                draw_car(screen, x, y, COLORS[cell])
            if cell in "srl":
                draw_car(screen, x, y, "#8291AB")

    if car < len(trips) and frame >= len(steps):
        points = []
        for position in path:
            points.append(center(position, size))
        pygame.draw.lines(screen, RED, False, points, 5)
        x, y = points[frame - len(steps)]
        draw_car(screen, x, y, RED)


def draw_screen(screen, grid, trips, car, frame, backtracks, status, paused, speed):
    screen.fill("#0A1325")
    label(screen, "Smart Parking", 24, 17, 32, WHITE, True)
    label(screen, "CS313   /   TEAM 38", 268, 31, 15, CYAN, True)
    if trips:
        status = "ALL PARKED"
        if car < len(trips):
            name, path, cost, steps = trips[car]
            status = "A* SEARCH" if frame < len(steps) else "DRIVING"
            if paused:
                status = "PAUSED"
    label(screen, status, 848, 22, 21, CYAN if trips else RED, True)
    draw_map(screen, grid, trips, car, frame)

    label(screen, f"Parked   {car} / {len(trips)}", 848, 83, 22, WHITE, True)
    if status != "SEARCH LIMIT REACHED":
        label(screen, f"Backtracks   {backtracks}", 848, 121, 17, GRAY)
    label(screen, "CAR", 848, 168, 14, GRAY, True)
    label(screen, "SLOT", 976, 168, 14, GRAY, True)
    label(screen, "COST", 1056, 168, 14, GRAY, True)
    first = max(0, min(car - 5, len(trips) - 12))
    for i in range(first, min(first + 12, len(trips))):
        name, path, cost, steps = trips[i]
        row, col = path[-1]
        y = 196 + (i - first) * 29
        if i == car:
            pygame.draw.rect(screen, "#214269", (839, y-2, 260, 27), 0, 5)
        label(screen, f"{i+1:02}   {name.title()}", 848, y, 16)
        label(screen, f"{row},{col}", 976, y, 16, COLORS[grid[row][col]])
        label(screen, cost, 1061, y, 16)

    if not trips:
        label(screen, "No cars parked.", 848, 207, 18)
        label(screen, "Check the batch and", 848, 243, 17, GRAY)
        label(screen, "available slots.", 848, 268, 17, GRAY)

    legend = [("Explored", BLUE), ("Frontier", ORANGE), ("Route", RED),
              ("S  Normal", CYAN), ("R  Accessible", COLORS["R"]), ("L  Large", COLORS["L"])]
    for i in range(len(legend)):
        title, color = legend[i]
        x = 24 + 134 * i
        pygame.draw.rect(screen, color, (x, 572, 13, 13), 0, 3)
        label(screen, title, x+21, 566, 16)
    label(screen, "SPACE   Pause / resume       N   Step       UP / DOWN   Speed       R   Restart       Q   Quit",
          24, 611, 17, GRAY)
    label(screen, f"{speed} steps / sec", 955, 611, 17, GRAY)
