

import pygame
import sys
import random
from datetime import datetime
from quotes import get_random_quote

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flyer")

# Colors
SKY_BLUE = (135, 206, 235)
RED = (230, 50, 50)
GREEN = (40, 160, 60)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Fonts
font = pygame.font.SysFont(None, 60)
score_font = pygame.font.SysFont(None, 45)
quote_font = pygame.font.SysFont(None, 26)
small_font = pygame.font.SysFont(None, 30)

# Clock
clock = pygame.time.Clock()


def reset_game():
    """Reset the game for a new round."""
    return {
        "bird_y": 300,
        "pipe_x": WIDTH,
        "gap_y": random.randint(200, 400),
        "score": 0,
        "game_over": False,
        "pipe_scored": False,
        "quote": "",
        "author": ""
    }


def save_score(score):
    """Append the date, time, and score to scores.txt."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("scores.txt", "a") as file:
        file.write(f"{current_time} - Score: {score}\n")


def draw_wrapped_text(text, font, color, center_x, y, max_width):
    """Wrap and center long text. Return the ending y position."""
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    for line in lines:
        rendered = font.render(line, True, color)

        x = center_x - rendered.get_width() // 2
        screen.blit(rendered, (x, y))

        y += font.get_height() + 7

    return y


# Bird settings
bird_x = 150
bird_radius = 20
bird_speed = 5

# Pipe settings
pipe_width = 70
pipe_gap = 180
pipe_speed = 4

# Start game
game = reset_game()
running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r and game["game_over"]:
                game = reset_game()

    if not game["game_over"]:

        # Keyboard controls
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            game["bird_y"] -= bird_speed

        if keys[pygame.K_DOWN]:
            game["bird_y"] += bird_speed

        # Keep bird inside screen
        game["bird_y"] = max(
            bird_radius,
            min(HEIGHT - bird_radius, game["bird_y"])
        )

        # Move pipes
        game["pipe_x"] -= pipe_speed

        # Create a new pipe
        if game["pipe_x"] + pipe_width < 0:
            game["pipe_x"] = WIDTH
            game["gap_y"] = random.randint(200, 400)
            game["pipe_scored"] = False

        # Create pipe rectangles
        top_pipe = pygame.Rect(
            game["pipe_x"],
            0,
            pipe_width,
            game["gap_y"] - pipe_gap // 2
        )

        bottom_pipe = pygame.Rect(
            game["pipe_x"],
            game["gap_y"] + pipe_gap // 2,
            pipe_width,
            HEIGHT - (game["gap_y"] + pipe_gap // 2)
        )

        # Bird collision rectangle
        bird_rect = pygame.Rect(
            bird_x - bird_radius,
            game["bird_y"] - bird_radius,
            bird_radius * 2,
            bird_radius * 2
        )

        # Detect collision
        if bird_rect.colliderect(top_pipe) or bird_rect.colliderect(bottom_pipe):

            game["game_over"] = True

            # Fetch a random quote
            game["quote"], game["author"] = get_random_quote()

            # Save final score
            save_score(game["score"])

        # Increase score after passing pipes
        if (
            not game["pipe_scored"]
            and game["pipe_x"] + pipe_width < bird_x
        ):
            game["score"] += 1
            game["pipe_scored"] = True

    # Draw background
    screen.fill(SKY_BLUE)

    # Display the game while it is running
    if not game["game_over"]:

        # Draw bird
        pygame.draw.circle(
            screen,
            RED,
            (bird_x, game["bird_y"]),
            bird_radius
        )

        # Draw top pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (
                game["pipe_x"],
                0,
                pipe_width,
                game["gap_y"] - pipe_gap // 2
            )
        )

        # Draw bottom pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (
                game["pipe_x"],
                game["gap_y"] + pipe_gap // 2,
                pipe_width,
                HEIGHT - (game["gap_y"] + pipe_gap // 2)
            )
        )

        # Display score
        score_text = score_font.render(
            f"Score: {game['score']}", True, BLACK
        )
        screen.blit(score_text, (20, 20))

    # Display the Game Over screen
    else:

        message = font.render("GAME OVER!", True, BLACK)

        screen.blit(
            message,
            (WIDTH // 2 - message.get_width() // 2, 85)
        )

        final_score = score_font.render(
            f"Final Score: {game['score']}", True, BLACK
        )

        screen.blit(
            final_score,
            (WIDTH // 2 - final_score.get_width() // 2, 160)
        )

        # Display the random quote in the center
        quote_end_y = draw_wrapped_text(
            game["quote"],
            quote_font,
            BLACK,
            WIDTH // 2,
            255,
            700
        )

        # Display author underneath the quote
        author_text = small_font.render(
            f"- {game['author']}", True, BLACK
        )

        screen.blit(
            author_text,
            (WIDTH // 2 - author_text.get_width() // 2, quote_end_y + 15)
        )

        # Restart instructions
        restart_text = small_font.render(
            "Press R to restart | ESC to quit",
            True,
            BLACK
        )

        screen.blit(
            restart_text,
            (WIDTH // 2 - restart_text.get_width() // 2, 535)
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
