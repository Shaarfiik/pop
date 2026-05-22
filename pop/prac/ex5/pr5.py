import pygame
import sys

# Инициализация pygame
pygame.init()

# Параметры окна
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Управление объектом с клавиатуры")

# Цвета
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)

# Параметры объекта (квадрата)
rect_size = 40
x = WIDTH // 2 - rect_size // 2
y = HEIGHT // 2 - rect_size // 2
speed = 5

# Основной цикл
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Обработка нажатий клавиш
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x > 0:
        x -= speed
    if keys[pygame.K_RIGHT] and x < WIDTH - rect_size:
        x += speed
    if keys[pygame.K_UP] and y > 0:
        y -= speed
    if keys[pygame.K_DOWN] and y < HEIGHT - rect_size:
        y += speed

    # Отрисовка
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (x, y, rect_size, rect_size))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()