"""
PSET04 - Plane Landing Game
   Added a blue sky, three white clouds, and two mountains
   to make the environment more attractive.

   Changed the airplane's original gray color to red
   to give it a more colorful appearance.

   Kept the original trees and green grass to create
   an outdoor environment.

   Added a dark gray runway with white markings to make
   the landing environment look more realistic.

   Organized the background elements so that the mountains,
   clouds, trees, grass, and runway appear together
   while the airplane is flying.

"""
import math
from dataclasses import dataclass
import pygame

WIDTH, HEIGHT = 1024, 600

SKY_COLOR = (135, 240, 255)
GRASS_COLOR = (128, 255, 100)
MOUNTAIN_COLOR = (100, 160, 180)
CLOUD_COLOR = (255, 255, 255)
RUNWAY_COLOR = (60, 60, 60)
RUNWAY_LINE_COLOR = (255, 255, 255)

GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
GROUND_LEVEL = HEIGHT - (GRASS_HEIGHT // 2)

TREE_SPACING = 173
MAX_PLANE_SPEED = 23
CRUISING_ALTITUDE = 50

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Plane Landing")
clock = pygame.time.Clock()


@dataclass
class Plane:
    x: int
    y: int
    state: str = "flying"
    speed: int = MAX_PLANE_SPEED
    rotation: int = 0
    color: tuple = (220, 30, 30)

    def draw(self):
        base_coords = [
            (-16, 0), (-13, 2), (-15, 7), (-12, 7),
            (-8, 2), (-1, 2), (-6, 6), (-5, 6),
            (8, 2), (16, 2), (19, -2), (8, -2),
            (-5, -8), (-6, -8), (-1, -2), (-13, -2)
        ]

        rotated = base_coords if self.rotation == 0 else [
            (
                x * math.cos(self.rotation) - y * math.sin(self.rotation),
                x * math.sin(self.rotation) + y * math.cos(self.rotation)
            )
            for x, y in base_coords
        ]

        coords = [
            (WIDTH // 2 + 4 * x, self.y - 4 * y)
            for x, y in rotated
        ]

        pygame.draw.polygon(screen, self.color, coords)

    def move(self):
        if self.state != "stopped":
            self.x += self.speed % TREE_SPACING

        if self.state == "flying":
            pass

        elif self.state == "descending":
            self.y += self.speed * 0.1

            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.color = (120, 0, 0)
                self.speed = 0
                self.y = GROUND_LEVEL

        elif self.state == "landing":
            self.y += self.speed * 0.1

            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.y = GROUND_LEVEL

        elif self.state == "touching":
            pass

        elif self.state == "down":
            pass

        elif self.state == "braking":
            self.speed -= 0.1

            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"

        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed += 0.1

            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED

        elif self.state == "rising":
            self.y -= self.speed * 0.1

            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0


plane = Plane(0, y=CRUISING_ALTITUDE)


# Draw clouds in the sky
def draw_cloud(x, y):
    pygame.draw.circle(screen, CLOUD_COLOR, (x, y), 25)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 25, y), 30)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 50, y), 25)
    pygame.draw.rect(screen, CLOUD_COLOR, (x, y, 50, 25))


# Draw mountains in the background
def draw_mountains():
    pygame.draw.polygon(screen, MOUNTAIN_COLOR, [
        (0, GRASS_TOP),
        (200, 250),
        (400, GRASS_TOP)
    ])

    pygame.draw.polygon(screen, MOUNTAIN_COLOR, [
        (300, GRASS_TOP),
        (600, 200),
        (900, GRASS_TOP)
    ])


# Draw trees
def draw_tree(x, y):
    pygame.draw.rect(screen, (139, 69, 19), (x - 5, y - 20, 10, 20))

    pygame.draw.polygon(screen, (0, 128, 0), [
        (x - 30, y - 20),
        (x + 30, y - 20),
        (x, y - 100)
    ])


# Draw the runway
def draw_runway():
    pygame.draw.rect(
        screen,
        RUNWAY_COLOR,
        (0, GRASS_TOP + 15, WIDTH, 70)
    )

    for x in range(20, WIDTH, 120):
        pygame.draw.rect(
            screen,
            RUNWAY_LINE_COLOR,
            (x, GRASS_TOP + 47, 60, 5)
        )


# Draw the entire environment
def draw_scene():
    if plane.state != "stopped":
        screen.fill(SKY_COLOR)

        draw_mountains()

        draw_cloud(150, 100)
        draw_cloud(500, 150)
        draw_cloud(800, 80)

        pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)

        x = -plane.x

        while x < WIDTH:
            draw_tree(x, GRASS_TOP)
            x += TREE_SPACING

        draw_runway()

        plane.draw()
        plane.move()

    clock.tick(60)
    pygame.display.flip()


# Main game loop
while True:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_DOWN and plane.state == "flying":
                plane.rotation = -0.2
                plane.state = "descending"

            elif event.key == pygame.K_UP and plane.state == "descending":
                plane.rotation = 0.2

                if plane.y < GROUND_LEVEL - 100:
                    plane.state = "rising"
                else:
                    plane.state = "landing"

            elif event.key == pygame.K_DOWN and plane.state == "touching":
                plane.rotation = 0
                plane.state = "down"

            elif event.key == pygame.K_RETURN and plane.state == "down":
                plane.state = "braking"

            elif event.key == pygame.K_RIGHT and plane.state == "stopped":
                plane.state = "starting"

            elif (
                event.key == pygame.K_UP
                and plane.state == "starting"
                and plane.speed == MAX_PLANE_SPEED
            ):
                plane.rotation = 0.1
                plane.state = "rising"

    draw_scene()
