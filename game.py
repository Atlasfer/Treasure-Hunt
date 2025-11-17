import pygame
import random
import math
import heapq
from collections import deque  # Untuk BFS
import os

# Inisialisasi Pygame
pygame.init()

# Ukuran layar dan grid
WIDTH, HEIGHT = 630, 690  # 21 cols x 30 = 630, 23 rows x 30 = 690
GRID_SIZE = 30  # Ukuran per grid cell
ROWS, COLS = HEIGHT // GRID_SIZE, WIDTH // GRID_SIZE  # 23 rows, 21 cols

# Warna
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)  # Player
YELLOW = (255, 255, 0)  # Key
RED = (255, 0, 0)  # Treasure
DARK_RED = (139, 0, 0)  # Enemy

# Setup layar
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pacman-Like Treasure Hunt with Ghost-Like Enemies")
clock = pygame.time.Clock()

# Map (23 rows x 21 cols)
map_grid = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1], 
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

def load_sprite(filename):
    """Load sprite dari folder images/ dengan path relatif"""
    path = os.path.join('images', filename)
    image = pygame.image.load(path).convert_alpha()  # convert_alpha() untuk transparansi
    image = pygame.transform.scale(image, (GRID_SIZE, GRID_SIZE))  # Resize ke 30x30
    return image
#Load sprites
key_sprite = load_sprite('key.png')
treasure_sprite = load_sprite('treasure.png')
wall_sprite = load_sprite('wall.png')

# Arah konstan
DIRECTION_RIGHT = 4
DIRECTION_UP = 3
DIRECTION_LEFT = 2
DIRECTION_DOWN = 1

# Target acak untuk musuh (pojok-pojok peta, DISESUAIKAN)
random_targets_for_enemies = [
    (1 * GRID_SIZE, 1 * GRID_SIZE),  # (30, 30)
    (1 * GRID_SIZE, (ROWS - 2) * GRID_SIZE),  # (30, 630)
    ((COLS - 2) * GRID_SIZE, 1 * GRID_SIZE),  # (570, 30)
    ((COLS - 2) * GRID_SIZE, (ROWS - 2) * GRID_SIZE)  # (570, 630)
]

# Fungsi untuk mendapatkan posisi random yang bebas (bukan wall)
def get_random_position():
    while True:
        grid_x = random.randint(1, COLS - 2)
        grid_y = random.randint(1, ROWS - 2)
        x = grid_x * GRID_SIZE
        y = grid_y * GRID_SIZE
        if map_grid[grid_y][grid_x] == 0:  # Hanya 0 = bebas
            return x, y

# Class untuk Player
class Player(pygame.Rect):
    def __init__(self, x, y):
        super().__init__(x, y, GRID_SIZE, GRID_SIZE)
        self.speed = 5

    def move(self, dx, dy):
        new_x = self.x + dx * self.speed
        new_y = self.y + dy * self.speed
        if self.is_valid_move(new_x, new_y):
            self.x = new_x
            self.y = new_y

    def is_valid_move(self, x, y):
        corners = [
            (x, y),
            (x + self.width - 1, y),
            (x, y + self.height - 1),
            (x + self.width - 1, y + self.height - 1)
        ]
        for cx, cy in corners:
            grid_x = int(cx // GRID_SIZE)
            grid_y = int(cy // GRID_SIZE)
            if 0 <= grid_y < ROWS and 0 <= grid_x < COLS:
                if map_grid[grid_y][grid_x] == 1:
                    return False
            else:
                return False  # Di luar batas
        return True

    def get_map_x(self):
        return int(self.x / GRID_SIZE)

    def get_map_y(self):
        return int(self.y / GRID_SIZE)

# Class untuk Enemy
class Enemy(pygame.Rect):
    def __init__(self, x, y):
        super().__init__(x, y, GRID_SIZE, GRID_SIZE)
        self.speed = 3
        self.direction = DIRECTION_RIGHT
        self.range = 5  # Jarak dalam grid 
        self.random_target_index = random.randint(0, 3)
        self.target = random_targets_for_enemies[self.random_target_index]
        self.last_target_change = pygame.time.get_ticks()

    def is_in_range(self, player):
        x_distance = abs(player.get_map_x() - self.get_map_x())
        y_distance = abs(player.get_map_y() - self.get_map_y())
        return math.sqrt(x_distance ** 2 + y_distance ** 2) <= self.range

    def change_random_direction(self):
        self.random_target_index = (self.random_target_index + 1) % 4
        self.target = random_targets_for_enemies[self.random_target_index]

    def move_forwards(self):
        if self.direction == DIRECTION_RIGHT:
            self.x += self.speed
        elif self.direction == DIRECTION_LEFT:
            self.x -= self.speed
        elif self.direction == DIRECTION_UP:
            self.y -= self.speed
        elif self.direction == DIRECTION_DOWN:
            self.y += self.speed

    def move_backwards(self):
        if self.direction == DIRECTION_RIGHT:
            self.x -= self.speed
        elif self.direction == DIRECTION_LEFT:
            self.x += self.speed
        elif self.direction == DIRECTION_UP:
            self.y += self.speed
        elif self.direction == DIRECTION_DOWN:
            self.y -= self.speed

    def check_collisions(self):
        grid_x = int(self.x / GRID_SIZE)
        grid_y = int(self.y / GRID_SIZE)
        grid_x_right = int((self.x * 0.99 + GRID_SIZE) / GRID_SIZE)
        grid_y_right = int((self.y * 0.99 + GRID_SIZE) / GRID_SIZE)

        positions = [
            (grid_y, grid_x),
            (grid_y_right, grid_x),
            (grid_y, grid_x_right),
            (grid_y_right, grid_x_right)
        ]
        
        for gy, gx in positions:
            if 0 <= gy < ROWS and 0 <= gx < COLS and map_grid[gy][gx] == 1:
                return True
        return False

    def get_map_x(self):
        return int(self.x / GRID_SIZE)

    def get_map_y(self):
        return int(self.y / GRID_SIZE)

    def get_map_x_right_side(self):
        return int((self.x * 0.99 + GRID_SIZE) / GRID_SIZE)

    def get_map_y_right_side(self):
        return int((self.y * 0.99 + GRID_SIZE) / GRID_SIZE)

    def calculate_new_direction(self, map_grid, dest_x, dest_y):
        mp = [row[:] for row in map_grid]
        queue = deque([{
            'x': self.get_map_x(),
            'y': self.get_map_y(),
            'right_x': self.get_map_x_right_side(),
            'right_y': self.get_map_y_right_side(),
            'moves': []
        }])

        while queue:
            popped = queue.popleft()
            if popped['x'] == dest_x and popped['y'] == dest_y:
                return popped['moves'][0] if popped['moves'] else None

            # Tandai sebagai visited
            if 0 <= popped['y'] < len(mp) and 0 <= popped['x'] < len(mp[0]):
                mp[popped['y']][popped['x']] = 1
                
            neighbors = self.add_neighbors(popped, mp)
            queue.extend(neighbors)

        return None  # Tidak ada jalur

    def add_neighbors(self, popped, mp):
        neighbors = []
        num_rows = len(mp)
        num_cols = len(mp[0])

        directions = [
            (DIRECTION_LEFT, -1, 0),
            (DIRECTION_RIGHT, 1, 0),
            (DIRECTION_UP, 0, -1),
            (DIRECTION_DOWN, 0, 1)
        ]

        for direction, dx, dy in directions:
            new_x = popped['x'] + dx
            new_y = popped['y'] + dy
            if 0 <= new_x < num_cols and 0 <= new_y < num_rows and mp[new_y][new_x] != 1:
                temp_moves = popped['moves'].copy()
                temp_moves.append(direction)
                neighbors.append({
                    'x': new_x,
                    'y': new_y,
                    'right_x': new_x,
                    'right_y': new_y,
                    'moves': temp_moves
                })

        return neighbors

    def change_direction_if_possible(self, map_grid, target_x, target_y):
        temp_direction = self.direction
        self.direction = self.calculate_new_direction(map_grid, target_x, target_y)

        if self.direction is None:
            self.direction = temp_direction
            return

        # Sesuaikan arah jika tidak sejajar dengan grid
        if (self.get_map_y() != self.get_map_y_right_side() and
                (self.direction == DIRECTION_LEFT or self.direction == DIRECTION_RIGHT)):
            self.direction = DIRECTION_UP
        if (self.get_map_x() != self.get_map_x_right_side() and
                self.direction == DIRECTION_UP):
            self.direction = DIRECTION_LEFT

        self.move_forwards()
        if self.check_collisions():
            self.move_backwards()
            self.direction = temp_direction
        else:
            self.move_backwards()

    def update(self, player):
        # Ganti target acak setiap 5 detik
        current_time = pygame.time.get_ticks()
        if current_time - self.last_target_change >= 5000:
            self.change_random_direction()
            self.last_target_change = current_time

        # Tentukan target
        if self.is_in_range(player):
            target_x = player.get_map_x()
            target_y = player.get_map_y()
        else:
            target_x = self.target[0] // GRID_SIZE
            target_y = self.target[1] // GRID_SIZE

        # Ubah arah jika memungkinkan
        self.change_direction_if_possible(map_grid, target_x, target_y)

        # Bergerak maju
        self.move_forwards()
        if self.check_collisions():
            self.move_backwards()

# Inisialisasi objek
player = Player(GRID_SIZE, GRID_SIZE)
key_pos = get_random_position()
treasure_pos = None
has_key = False
enemies = [Enemy(*get_random_position()) for _ in range(3)]

# Fungsi untuk draw map
def draw_map():
    for row in range(ROWS):
        for col in range(COLS):
            if map_grid[row][col] == 1:
                screen.blit(wall_sprite, (col * GRID_SIZE, row * GRID_SIZE))

# Game loop
running = True
font = pygame.font.Font(None, 36)
while running:
    screen.fill(BLACK)
    draw_map()

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Gerak player
    keys = pygame.key.get_pressed()
    dx, dy = 0, 0
    if keys[pygame.K_LEFT]:
        dx = -1
    if keys[pygame.K_RIGHT]:
        dx = 1
    if keys[pygame.K_UP]:
        dy = -1
    if keys[pygame.K_DOWN]:
        dy = 1
    if dx or dy:
        player.move(dx, dy)

    # Update enemies
    for enemy in enemies:
        enemy.update(player)

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw key jika belum diambil
    if not has_key:
        screen.blit(key_sprite, (key_pos[0], key_pos[1], GRID_SIZE, GRID_SIZE))

    # Draw treasure jika sudah punya key
    if has_key and treasure_pos:
        screen.blit(treasure_sprite, (treasure_pos[0], treasure_pos[1], GRID_SIZE, GRID_SIZE))

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, DARK_RED, enemy)

    # Cek collision dengan key
    if not has_key and player.colliderect(pygame.Rect(key_pos[0], key_pos[1], GRID_SIZE, GRID_SIZE)):
        has_key = True
        treasure_pos = get_random_position()

    # Cek collision dengan treasure
    if has_key and treasure_pos and player.colliderect(pygame.Rect(treasure_pos[0], treasure_pos[1], GRID_SIZE, GRID_SIZE)):
        win_text = font.render("YOU WIN!", True, YELLOW)
        screen.blit(win_text, (WIDTH//2 - 100, HEIGHT//2))
        pygame.display.flip()
        pygame.time.wait(2000)
        running = False

    # Cek collision dengan enemies
    for enemy in enemies:
        if player.colliderect(enemy):
            lose_text = font.render("GAME OVER!", True, RED)
            screen.blit(lose_text, (WIDTH//2 - 100, HEIGHT//2))
            pygame.display.flip()
            pygame.time.wait(2000)
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()