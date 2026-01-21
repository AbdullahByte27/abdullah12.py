import pygame

# شروع pygame
pygame.init()

# رنگ‌ها
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)

# اندازه صفحه
WIDTH = 1280
HEIGHT = 720

# ساخت پنجره
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Step 1")

# ساعت
clock = pygame.time.Clock()

# فونت
font = pygame.font.SysFont(None, 50)

# حلقه اصلی
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # پس‌زمینه
    screen.fill(WHITE)

    # متن
    text = font.render("Snake Game - Practice", True, BLUE)
    screen.blit(text, (WIDTH // 3, HEIGHT // 2))

    # آپدیت صفحه
    pygame.display.update()

    # سرعت
    clock.tick(60)

# خروج
pygame.quit()
