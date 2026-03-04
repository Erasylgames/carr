import pygame
import sys

# Инициализация
pygame.init()

# Терезе өлшемі
WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Game")

# Түстер
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Бастапқы позиция
x, y = WIDTH // 2, HEIGHT // 2
speed = 5

# Ойын циклі
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (x, y, 50, 50))
    pygame.display.flip()

pygame.quit()
sys.exit()
