import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (20, 20, 20)
GREEN = (0, 220, 100)
DARK_GREEN = (0, 150, 70)
RED = (255, 50, 50)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)

# Fonts
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 50)

clock = pygame.time.Clock()

# Snake settings
snake = [(300, 300), (280, 300), (260, 300)]
direction = (CELL_SIZE, 0)

# Food position
food = (
    random.randrange(0, WIDTH, CELL_SIZE),
    random.randrange(0, HEIGHT, CELL_SIZE)
)

score = 0
game_over = False

# Movement timer
MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 120)


def create_food():
    while True:
        position = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE)
        )
        if position not in snake:
            return position


def draw_snake():
    for index, part in enumerate(snake):
        color = GREEN if index == 0 else DARK_GREEN
        pygame.draw.rect(
            screen, color,
            (part[0], part[1], CELL_SIZE, CELL_SIZE),
            border_radius=5
        )


def show_text(text, x, y, color=WHITE):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def restart_game():
    global snake, direction, food, score, game_over

    snake = [(300, 300), (280, 300), (260, 300)]
    direction = (CELL_SIZE, 0)
    food = create_food()
    score = 0
    game_over = False


# Main game loop
while True:

    screen.fill(BLACK)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                direction = (0, -CELL_SIZE)

            elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                direction = (0, CELL_SIZE)

            elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                direction = (-CELL_SIZE, 0)

            elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                direction = (CELL_SIZE, 0)

            elif event.key == pygame.K_r and game_over:
                restart_game()

        if event.type == MOVE_EVENT and not game_over:

            # Move snake
            head_x = snake[0][0] + direction[0]
            head_y = snake[0][1] + direction[1]

            new_head = (head_x, head_y)

            # Check food
            eating = new_head == food

            # Check wall collision
            if (head_x < 0 or head_x >= WIDTH or
                    head_y < 0 or head_y >= HEIGHT):
                game_over = True

            # Check self collision
            body = snake if eating else snake[:-1]

            if new_head in body:
                game_over = True

            if not game_over:

                snake.insert(0, new_head)

                if eating:
                    score += 10
                    food = create_food()
                else:
                    snake.pop()

    # Draw food
    pygame.draw.rect(
        screen, RED,
        (food[0], food[1], CELL_SIZE, CELL_SIZE),
        border_radius=8
    )

    # Draw snake
    draw_snake()

    # Display score
    show_text("Score: " + str(score), 10, 10, YELLOW)

    # Game over screen
    if game_over:

        title = big_font.render("GAME OVER", True, RED)
        screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, 230)
        )

        show_text(
            "Final Score: " + str(score),
            205, 300, YELLOW
        )

        show_text(
            "Press R to Restart",
            175, 360, WHITE
        )

    pygame.display.update()
    clock.tick(60)