import pygame
import sys

pygame.init()

WINDOW_WIDTH = 300
WINDOW_HEIGHT = 300
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BLUE = (135, 206, 235)
ORANGE = (255, 165, 0)
BROWN = (139, 69, 19)
YELLOW = (255, 255, 0)
GRAY = (100, 100, 100)

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Lumememm - Metsjärv")
clock = pygame.time.Clock()


def draw_sun():
    # Päikese keskpunkt
    center_x, center_y = 290, 10

    # Päike
    pygame.draw.circle(screen, YELLOW, (center_x, center_y), 25)

    # Kiired
    for i in range(0, 360, 30):
        direction = pygame.math.Vector2(1, 0).rotate(i)
        x = center_x + 40 * direction.x
        y = center_y + 40 * direction.y
        pygame.draw.line(screen, YELLOW, (center_x, center_y), (x, y), 2)


def draw_cloud(x, y):
    pygame.draw.circle(screen, WHITE, (x, y), 15)
    pygame.draw.circle(screen, WHITE, (x + 15, y + 5), 15)
    pygame.draw.circle(screen, WHITE, (x - 15, y + 5), 15)


def draw_snowman(center_x, center_y):
    # Keha
    pygame.draw.circle(screen, WHITE, (center_x, center_y + 45), 40)
    pygame.draw.circle(screen, WHITE, (center_x, center_y - 15), 30)
    pygame.draw.circle(screen, WHITE, (center_x, center_y - 60), 20)

    # Silmad
    pygame.draw.circle(screen, BLACK, (center_x - 8, center_y - 65), 3)
    pygame.draw.circle(screen, BLACK, (center_x + 8, center_y - 65), 3)

    # Nina
    pygame.draw.polygon(screen, ORANGE, [
        (center_x, center_y - 58),
        (center_x + 10, center_y - 55),
        (center_x, center_y - 52)
    ])

    # Nööbid (3tk)
    body_center_y = center_y - 15

    for i in range(3):
        pygame.draw.circle(screen, BLACK, (center_x, body_center_y - 10 + i * 10), 4)

    # Käed
    pygame.draw.line(screen, BROWN, (center_x - 30, center_y - 20), (center_x - 70, center_y - 40), 3)
    pygame.draw.line(screen, BROWN, (center_x + 30, center_y - 20), (center_x + 70, center_y - 40), 3)

    # Hari (paremas käes)
    pygame.draw.line(screen, BROWN, (center_x + 70, center_y - 70), (center_x + 70, center_y - 10), 3)
    pygame.draw.rect(screen, BROWN, (center_x + 60, center_y - 15, 20, 10))
    pygame.draw.rect(screen, GRAY, (center_x + 60, center_y - 10, 20, 10))

    # Kübar
    pygame.draw.rect(screen, BLACK, (center_x - 20, center_y - 85, 40, 10))
    pygame.draw.rect(screen, BLACK, (center_x - 15, center_y - 110, 30, 25))


running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Taust
    screen.fill(LIGHT_BLUE)

    # Päike
    draw_sun()

    # Pilved kõrgemal ja eemal lumememmest
    draw_cloud(50, 75)
    draw_cloud(120, 20)
    draw_cloud(220, 35)

    # Lumememm
    draw_snowman(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)

    pygame.display.flip()

pygame.quit()
sys.exit()