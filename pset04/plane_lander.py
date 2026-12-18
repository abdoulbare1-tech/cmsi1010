
"""
A simple plane landing game with a colorful outdoor environment.

Controls:
Down arrow: Descend.
Up arrow: Raise the nose or take off.
Return: Brake.
Right arrow: Start the airplane.
"""

import math
from dataclasses import dataclass

import pygame


# Screen settings
WIDTH = 1024
HEIGHT = 600
FRAME_RATE = 60

# Colors
SKY_COLOR = (135, 240, 255)
GRASS_COLOR = (128, 255, 100)
MOUNTAIN_COLOR = (100, 160, 180)
CLOUD_COLOR = (255, 255, 255)
RUNWAY_COLOR = (60, 60, 60)
RUNWAY_LINE_COLOR = (255, 255, 255)
TREE_TRUNK_COLOR = (139, 69, 19)
TREE_LEAF_COLOR = (0, 128, 0)
PLANE_COLOR = (220, 30, 30)
CRASH_COLOR = (120, 0, 0)

# Environment positions and dimensions
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)
GROUND_LEVEL = HEIGHT - (GRASS_HEIGHT // 2)

TREE_SPACING = 173
TREE_TRUNK_WIDTH = 10
TREE_TRUNK_HEIGHT = 20
TREE_LEAF_WIDTH = 60
TREE_LEAF_HEIGHT = 80

RUNWAY_HEIGHT = 70
RUNWAY_TOP_OFFSET = 15
RUNWAY_LINE_SPACING = 120
RUNWAY_LINE_WIDTH = 60
RUNWAY_LINE_HEIGHT = 5
RUNWAY_LINE_Y_OFFSET = 47

# Plane settings
MAX_PLANE_SPEED = 23
CRUISING_ALTITUDE = 50
MOVEMENT_FACTOR = 0.1
PLANE_SCALE = 4
PLANE_CENTER_OFFSET = 4


@dataclass
class Plane:
    """Represent the airplane and its movement."""

    x: int
    y: int
    state: str = "flying"
    speed: float = MAX_PLANE_SPEED
    rotation: float = 0
    color: tuple = PLANE_COLOR

    def draw(self):
        """Draw the airplane on the screen."""
        base_coords = [
            (-16, 0), (-13, 2), (-15, 7), (-12, 7),
            (-8, 2), (-1, 2), (-6, 6), (-5, 6),
            (8, 2), (16, 2), (19, -2), (8, -2),
            (-5, -8), (-6, -8), (-1, -2), (-13, -2)
        ]

        rotated = [
            (
                x * math.cos(self.rotation) - y * math.sin(self.rotation),
                x * math.sin(self.rotation) + y * math.cos(self.rotation)
            )
            for x, y in base_coords
        ]

        coords = [
            (
                WIDTH // 2 + PLANE_CENTER_OFFSET
                + PLANE_SCALE * x,
                self.y - PLANE_SCALE * y
            )
            for x, y in rotated
        ]

        pygame.draw.polygon(screen, self.color, coords)

    def move(self):
        """Update the airplane's position and state."""
        if self.state != "stopped":
            self.x += self.speed % TREE_SPACING

        if self.state == "descending":
            self.y += self.speed * MOVEMENT_FACTOR

            if self.y >= GROUND_LEVEL:
                self.state = "crashed"
                self.color = CRASH_COLOR
                self.speed = 0
                self.y = GROUND_LEVEL

        elif self.state == "landing":
            self.y += self.speed * MOVEMENT_FACTOR

            if self.y >= GROUND_LEVEL:
                self.state = "touching"
                self.y = GROUND_LEVEL

        elif self.state == "braking":
            self.speed -= MOVEMENT_FACTOR

            if self.speed <= 0:
                self.speed = 0
                self.state = "stopped"

        elif self.state == "starting":
            self.y = GROUND_LEVEL
            self.speed += MOVEMENT_FACTOR

            if self.speed >= MAX_PLANE_SPEED:
                self.speed = MAX_PLANE_SPEED

        elif self.state == "rising":
            self.y -= self.speed * MOVEMENT_FACTOR

            if self.y <= CRUISING_ALTITUDE:
                self.y = CRUISING_ALTITUDE
                self.state = "flying"
                self.rotation = 0


def draw_cloud(x, y):
    """Draw a white cloud using circles and a rectangle."""
    pygame.draw.circle(screen, CLOUD_COLOR, (x, y), 25)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 25, y), 30)
    pygame.draw.circle(screen, CLOUD_COLOR, (x + 50, y), 25)
    pygame.draw.rect(screen, CLOUD_COLOR, (x, y, 50, 25))


def draw_mountains():
    """Draw two mountains in the background."""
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


def draw_tree(x, y):
    """Draw a tree with a brown trunk and green leaves."""
    pygame.draw.rect(
        screen,
        TREE_TRUNK_COLOR,
        (
            x - TREE_TRUNK_WIDTH // 2,
            y - TREE_TRUNK_HEIGHT,
            TREE_TRUNK_WIDTH,
            TREE_TRUNK_HEIGHT
        )
    )

    pygame.draw.polygon(screen, TREE_LEAF_COLOR, [
        (x - TREE_LEAF_WIDTH // 2, y - TREE_TRUNK_HEIGHT),
        (x + TREE_LEAF_WIDTH // 2, y - TREE_TRUNK_HEIGHT),
        (x, y - TREE_TRUNK_HEIGHT - TREE_LEAF_HEIGHT)
    ])


def draw_runway():
    """Draw the dark runway and its white markings."""
    pygame.draw.rect(
        screen,
        RUNWAY_COLOR,
        (
            0,
            GRASS_TOP + RUNWAY_TOP_OFFSET,
            WIDTH,
            RUNWAY_HEIGHT
        )
    )

    for x in range(20, WIDTH, RUNWAY_LINE_SPACING):
        pygame.draw.rect(
            screen,
            RUNWAY_LINE_COLOR,
            (
                x,
                GRASS_TOP + RUNWAY_LINE_Y_OFFSET,
                RUNWAY_LINE_WIDTH,
                RUNWAY_LINE_HEIGHT
            )
        )


def draw_scene():
    """Draw the background, runway, trees, and airplane."""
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

    clock.tick(FRAME_RATE)
    pygame.display.flip()


def main():
    """Run the plane landing game."""
    global screen, clock, plane

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Plane Landing")
    clock = pygame.time.Clock()

    plane = Plane(0, y=CRUISING_ALTITUDE)

    running = True

    while running:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_DOWN and plane.state == "flying":
                    plane.rotation = -0.2
                    plane.state = "descending"

                elif (
                    event.key == pygame.K_UP
                    and plane.state == "descending"
                ):
                    plane.rotation = 0.2

                    if plane.y < GROUND_LEVEL - 100:
                        plane.state = "rising"
                    else:
                        plane.state = "landing"

                elif (
                    event.key == pygame.K_DOWN
                    and plane.state == "touching"
                ):
                    plane.rotation = 0
                    plane.state = "down"

                elif (
                    event.key == pygame.K_RETURN
                    and plane.state == "down"
                ):
                    plane.state = "braking"

                elif (
                    event.key == pygame.K_RIGHT
                    and plane.state == "stopped"
                ):
                    plane.state = "starting"

                elif (
                    event.key == pygame.K_UP
                    and plane.state == "starting"
                    and plane.speed == MAX_PLANE_SPEED
                ):
                    plane.rotation = 0.1
                    plane.state = "rising"

        draw_scene()

    pygame.quit()


if __name__ == "__main__":
    main()
