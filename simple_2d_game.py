import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Prosta gra 2D")  # Poprawny tytuł okna
clock = pygame.time.Clock()

# Mapa (1 = ściana, 0 = puste)
MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1]
]
TILE_SIZE = 64
MAP_HEIGHT, MAP_WIDTH = len(MAP), len(MAP[0])

# Gracz
player_x, player_y = 1.5 * TILE_SIZE, 1.5 * TILE_SIZE
player_size = 20
player_speed = 5.0

# Kolory
BACKGROUND = (34, 139, 34)  # Zielone tło
PLAYER = (255, 0, 0)       # Czerwony gracz
WALL = (100, 100, 100)     # Szare ściany

def check_collision(new_x, new_y):
    col = int(new_x // TILE_SIZE)
    row = int(new_y // TILE_SIZE)
    return not (0 <= row < MAP_HEIGHT and 0 <= col < MAP_WIDTH and MAP[row][col] == 0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

    keys = pygame.key.get_pressed()
    dt = clock.tick(60) / 1000
    new_x, new_y = player_x, player_y
    if keys[pygame.K_UP]:
        new_y -= player_speed * dt * 60
    if keys[pygame.K_DOWN]:
        new_y += player_speed * dt * 60
    if keys[pygame.K_LEFT]:
        new_x -= player_speed * dt * 60
    if keys[pygame.K_RIGHT]:
        new_x += player_speed * dt * 60

    # Kolizje
    if not check_collision(new_x, player_y):
        player_x = new_x
    if not check_collision(player_x, new_y):
        player_y = new_y
    print("Player:", player_x, player_y)  # Debug pozycji gracza

    # Renderowanie
    screen.fill(BACKGROUND)
    for row in range(MAP_HEIGHT):
        for col in range(MAP_WIDTH):
            if MAP[row][col] == 1:
                pygame.draw.rect(screen, WALL, (col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE))
    pygame.draw.rect(screen, PLAYER, (player_x - player_size // 2, player_y - player_size // 2, player_size, player_size))
    print("Rendering")  # Debug renderowania
    pygame.display.flip()

pygame.quit()
sys.exit()
