import pygame
from src.drawing import draw_screen


def run(grid, trips, backtracks, status):
    pygame.init()
    screen = pygame.display.set_mode((1120, 660))
    pygame.display.set_caption("Smart Parking  |  CS313  -  Discussion 38")
    clock = pygame.time.Clock()
    speed = 18
    car = 0
    frame = 0
    paused = False
    running = True

    while running:
        one_step = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                if event.key == pygame.K_SPACE:
                    paused = not paused
                if event.key == pygame.K_n:
                    paused = True
                    one_step = True
                if event.key == pygame.K_UP:
                    speed = min(speed + 4, 60)
                if event.key == pygame.K_DOWN:
                    speed = max(speed - 4, 2)
                if event.key == pygame.K_r:
                    car = 0
                    frame = 0
                    paused = False

        draw_screen(screen, grid, trips, car, frame, backtracks, status, paused, speed)
        pygame.display.flip()

        # First replay A* expansions, then move along the chosen path.
        if car < len(trips) and (not paused or one_step):
            name, path, cost, steps = trips[car]
            frame += 1
            if frame >= len(steps) + len(path):
                car += 1
                frame = 0
        clock.tick(speed)

    pygame.quit()
