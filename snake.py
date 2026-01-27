import pygame
import random
import sys

pygame.init()

# ---------- تنظیمات پنجره ----------
width, height = 600, 400
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# ---------- رنگ‌ها ----------
black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)
white = (255, 255, 255)

block_size = 20

# ---------- مار ----------
snake_pos = [100, 50]
snake_body = [[100, 50]]

direction = 'RIGHT'
change_to = direction

# ---------- غذا ----------
food_pos = [
    random.randrange(0, width, block_size),
    random.randrange(0, height, block_size)
]

# ---------- امتیاز ----------
score = 0
font = pygame.font.SysFont("arial", 25)

def show_score():
    score_text = font.render(f"Score: {score}", True, white)
    window.blit(score_text, (10, 10))

# ---------- سرعت ----------
clock = pygame.time.Clock()
snake_speed = 10

# ---------- حلقه اصلی ----------
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != 'DOWN':
                change_to = 'UP'
            elif event.key == pygame.K_DOWN and direction != 'UP':
                change_to = 'DOWN'
            elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                change_to = 'LEFT'
            elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                change_to = 'RIGHT'

    direction = change_to

    # ---------- حرکت مار ----------
    if direction == 'UP':
        snake_pos[1] -= block_size
    elif direction == 'DOWN':
        snake_pos[1] += block_size
    elif direction == 'LEFT':
        snake_pos[0] -= block_size
    elif direction == 'RIGHT':
        snake_pos[0] += block_size

    snake_body.insert(0, list(snake_pos))

    # ---------- خوردن غذا (اصلاح شده) ----------
    snake_rect = pygame.Rect(
        snake_pos[0], snake_pos[1], block_size, block_size
    )
    food_rect = pygame.Rect(
        food_pos[0], food_pos[1], block_size, block_size
    )

    if snake_rect.colliderect(food_rect):
        score += 1
        food_pos = [
            random.randrange(0, width, block_size),
            random.randrange(0, height, block_size)
        ]
    else:
        snake_body.pop()

    # ---------- برخورد با دیوار ----------
    if (snake_pos[0] < 0 or snake_pos[0] >= width or
        snake_pos[1] < 0 or snake_pos[1] >= height):
        running = False

    # ---------- برخورد با خودش ----------
    for block in snake_body[1:]:
        if snake_pos == block:
            running = False

    # ---------- رسم ----------
    window.fill(black)

    for pos in snake_body:
        pygame.draw.rect(
            window, green,
            pygame.Rect(pos[0], pos[1], block_size, block_size)
        )

    pygame.draw.rect(
        window, red,
        pygame.Rect(food_pos[0], food_pos[1], block_size, block_size)
    )

    show_score()

    pygame.display.update()
    clock.tick(snake_speed)

pygame.quit()
sys.exit()



import pygame
import random
import sys

pygame.init()

# ---------- تنظیمات پنجره ----------
WIDTH, HEIGHT = 600, 400
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# ---------- رنگ‌ها ----------
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)
WHITE = (255, 255, 255)

BLOCK_SIZE = 20
SPEED = 10
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 25)
big_font = pygame.font.SysFont("arial", 50)

# ---------- تابع نمایش امتیاز ----------
def show_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    window.blit(text, (10, 10))

# ---------- تابع نمایش Game Over ----------
def show_game_over(score):
    window.fill(BLACK)
    over_text = big_font.render("GAME OVER", True, RED)
    score_text = font.render(f"Score: {score}", True, WHITE)
    restart_text = font.render("Press SPACE to Restart or ESC to Quit", True, WHITE)
    
    window.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//3))
    window.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
    window.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//1.5))
    pygame.display.update()

# ---------- تابع شروع بازی ----------
def game_loop():
    # مار
    snake_pos = [100, 50]
    snake_body = [[100, 50]]
    direction = 'RIGHT'
    change_to = direction

    # غذا
    food_pos = [
        random.randrange(0, WIDTH, BLOCK_SIZE),
        random.randrange(0, HEIGHT, BLOCK_SIZE)
    ]

    score = 0
    running = True
    game_over = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != 'DOWN':
                    change_to = 'UP'
                elif event.key == pygame.K_DOWN and direction != 'UP':
                    change_to = 'DOWN'
                elif event.key == pygame.K_LEFT and direction != 'RIGHT':
                    change_to = 'LEFT'
                elif event.key == pygame.K_RIGHT and direction != 'LEFT':
                    change_to = 'RIGHT'
                elif game_over and event.key == pygame.K_SPACE:
                    return True  # Restart
                elif game_over and event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        if not game_over:
            direction = change_to

            # حرکت مار
            if direction == 'UP':
                snake_pos[1] -= BLOCK_SIZE
            elif direction == 'DOWN':
                snake_pos[1] += BLOCK_SIZE
            elif direction == 'LEFT':
                snake_pos[0] -= BLOCK_SIZE
            elif direction == 'RIGHT':
                snake_pos[0] += BLOCK_SIZE

            snake_body.insert(0, list(snake_pos))

            # برخورد با غذا
            snake_rect = pygame.Rect(snake_pos[0], snake_pos[1], BLOCK_SIZE, BLOCK_SIZE)
            food_rect = pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE)

            if snake_rect.colliderect(food_rect):
                score += 1
                food_pos = [
                    random.randrange(0, WIDTH, BLOCK_SIZE),
                    random.randrange(0, HEIGHT, BLOCK_SIZE)
                ]
            else:
                snake_body.pop()

            # برخورد با دیوار
            if (snake_pos[0] < 0 or snake_pos[0] >= WIDTH or
                snake_pos[1] < 0 or snake_pos[1] >= HEIGHT):
                game_over = True

            # برخورد با خودش
            for block in snake_body[1:]:
                if snake_pos == block:
                    game_over = True

            # رسم
            window.fill(BLACK)
            for block in snake_body:
                pygame.draw.rect(window, GREEN, pygame.Rect(block[0], block[1], BLOCK_SIZE, BLOCK_SIZE))
            pygame.draw.rect(window, RED, pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE))
            show_score(score)
            pygame.display.update()
            clock.tick(SPEED)
        else:
            show_game_over(score)

# ---------- حلقه اصلی بازی ----------
while True:
    restart = game_loop()
    if not restart:
        break

pygame.quit()
sys.exit()



