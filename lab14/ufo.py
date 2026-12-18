from dataclasses import dataclass
import pygame

WIDTH, HEIGHT = 800, 600
SKY_COLOR = (0, 255, 255)
SUN_COLOR = (255, 200, 0)
SUN_POSITION = (WIDTH - 100, 100)
SUN_RADIUS = 150
GRASS_COLOR = (0, 128, 0)
GRASS_HEIGHT = 100
GRASS_TOP = HEIGHT - GRASS_HEIGHT
GRASS_RECTANGLE = (0, GRASS_TOP, WIDTH, GRASS_HEIGHT)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Invasion")
clock = pygame.time.Clock()


@dataclass
class UFO:
    x: int
    y: int
    width: int = 100
    height: int = 30
    color: tuple = (128, 128, 128)
    speed: int = 1

    def move(self):
        self.x += self.speed
        if self.x > WIDTH:
            self.x = -self.width

    def draw(self):
        pygame.draw.ellipse(
            screen, self.color, (self.x, self.y, self.width, self.height))
        pygame.draw.ellipse(
            screen, self.color,
            (self.x + self.width//4, self.y-self.height//3, self.width//2, self.height))


ufos = [
    UFO(x=0, y=50),
    UFO(x=200, y=100, speed=3.5, width=80, height=20),
    UFO(x=400, y=150, color=(1, 160, 160), width=120, speed=3),
    UFO(x=600, y=200, color=(20, 220, 160), speed=4),
    UFO(x=150, y=180, color=(100, 200, 255), speed=10, width=200, height=50),

    # additional UFOs
    UFO(x=100, y=250, color=(255, 0, 0), speed=2),
    UFO(x=300, y=300, color=(255, 100, 200), speed=5, width=80),
    UFO(x=500, y=350, color=(0, 0, 255), speed=3, width=130),
    UFO(x=650, y=80, color=(255, 255, 0), speed=6, height=40),
    UFO(x=350, y=200, color=(128, 0, 128), speed=8, width=150, height=45)
]


def draw_scene():
    screen.fill(SKY_COLOR)
    pygame.draw.circle(screen, SUN_COLOR, SUN_POSITION, SUN_RADIUS)
    pygame.draw.rect(screen, GRASS_COLOR, GRASS_RECTANGLE)
    for ufo in ufos:
        ufo.draw()
        ufo.move()
        clock.tick(220)
    pygame.display.flip()


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            raise SystemExit
    draw_scene()
