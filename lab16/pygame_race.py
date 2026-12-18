
import pygame
import math

pygame.init()

WIDTH = 900
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pod Racing")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)
big_font = pygame.font.SysFont(None, 60)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (30, 150, 50)
GRAY = (100, 100, 100)
YELLOW = (255, 220, 0)

FINISH_X = 800

# Each pod has a name, color, velocity function, and distance.
pods = [
    {"name": "Solid Performer", "color": (255, 0, 0),
     "velocity": lambda t: min(t, 20), "distance": 0},

    {"name": "Slow Starter", "color": (0, 0, 255),
     "velocity": lambda t: 0 if t < 5 else min(25, (t - 5) * 2),
     "distance": 0},

    {"name": "Speed Demon", "color": (255, 150, 0),
     "velocity": lambda t: min(50, t * 2), "distance": 0},

    {"name": "Accelerator", "color": (150, 0, 200),
     "velocity": lambda t: 5 + t * 1.5, "distance": 0},

    {"name": "Roller Coaster", "color": (0, 180, 180),
     "velocity": lambda t: 20 + 10 * math.sin(t / 3),
     "distance": 0},

    {"name": "The Sprinter", "color": (255, 255, 0),
     "velocity": lambda t: 40 if t < 5 else 10, "distance": 0}
]

paused = False
finished = False
winner = None
time_elapsed = 0


def reset_race():
    global paused, finished, winner, time_elapsed

    paused = False
    finished = False
    winner = None
    time_elapsed = 0

    for pod in pods:
        pod["distance"] = 0


def draw_scene():
    screen.fill(WHITE)

    # Draw race track
    pygame.draw.rect(screen, GREEN, (0, 50, WIDTH, 500))

    # Draw finish line
    pygame.draw.line(
        screen, WHITE, (FINISH_X, 50), (FINISH_X, 550), 6
    )

    # Draw each pod
    for i, pod in enumerate(pods):
        y = 100 + i * 75
        x = min(20 + pod["distance"], FINISH_X - 20)

        pygame.draw.circle(
            screen, pod["color"], (int(x), y), 20
        )

        label = font.render(pod["name"], True, WHITE)
        screen.blit(label, (20, y - 30))

    if paused:
        message = big_font.render("PAUSED", True, YELLOW)
        screen.blit(message, (WIDTH // 2 - 100, 20))

    if winner:
        message = big_font.render(
            winner + " WINS!", True, YELLOW
        )
        screen.blit(message, (WIDTH // 2 - 150, 560))

    pygame.display.flip()


running = True

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not finished:
                paused = not paused

            elif event.key == pygame.K_r:
                reset_race()

    if not paused and not finished:
        time_elapsed += dt

        for pod in pods:
            velocity = max(0, pod["velocity"](time_elapsed))
            pod["distance"] += velocity * dt

            if pod["distance"] >= FINISH_X - 20:
                finished = True
                winner = pod["name"]
                break

    draw_scene()

pygame.quit()
