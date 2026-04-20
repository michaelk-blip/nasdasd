import pygame
import random
import sys

pygame.init()

# Настройки окна
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Поймай квадрат")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Игрок
player_size = 50
player_x = WIDTH // 2
player_y = HEIGHT - 70
player_speed = 6

# Цель
target_size = 30
target_x = random.randint(0, WIDTH - target_size)
target_y = 0
target_speed = 5

score = 0
game_over = False

def draw_text(text, x, y, color=(255, 255, 255)):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if not game_over:
        # Управление
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
            player_x += player_speed

        # Движение цели
        target_y += target_speed

        # Столкновение
        player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
        target_rect = pygame.Rect(target_x, target_y, target_size, target_size)

        if player_rect.colliderect(target_rect):
            score += 1
            target_x = random.randint(0, WIDTH - target_size)
            target_y = 0
            target_speed += 0.3

        # Если цель упала вниз — конец игры
        if target_y > HEIGHT:
            game_over = True

    # Рисование
    screen.fill((30, 30, 30))

    pygame.draw.rect(screen, (0, 200, 0), (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, (200, 50, 50), (target_x, target_y, target_size, target_size))

    draw_text(f"Score: {score}", 10, 10)

    if game_over:
        draw_text("GAME OVER", WIDTH // 2 - 90, HEIGHT // 2 - 20, (255, 255, 0))
        draw_text("Restart the program", WIDTH // 2 - 130, HEIGHT // 2 + 20, (255, 255, 255))

    pygame.display.flip()
    clock.tick(60)