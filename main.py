import pygame
import time
from dfs_generator import generate_maze
from bfs_solver import bfs
from astar_solver import astar

# ---------------- SETTINGS ----------------
MAZE_SIZE = 21
CELL_SIZE = 28
PANEL_HEIGHT = 100

WIDTH = MAZE_SIZE * CELL_SIZE
HEIGHT = MAZE_SIZE * CELL_SIZE + PANEL_HEIGHT

# Colors
BG = (18, 18, 28)
WALL = (40, 44, 52)
PATH = (240, 240, 240)
BFS_COLOR = (80, 170, 255)
ASTAR_COLOR = (255, 100, 100)
START_COLOR = (60, 220, 120)
END_COLOR = (255, 220, 60)
GRID = (70, 70, 80)
BUTTON = (45, 45, 65)
BUTTON_HOVER = (70, 70, 100)
TEXT = (255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Pathfinder Visualizer")

font = pygame.font.SysFont("Arial", 22)
small_font = pygame.font.SysFont("Arial", 18)

# ---------------- FUNCTIONS ----------------
def create_maze():
    maze = generate_maze(MAZE_SIZE, MAZE_SIZE)
    start = (1, 1)
    end = (MAZE_SIZE - 2, MAZE_SIZE - 2)

    t1 = time.time()
    bfs_path = bfs(maze, start, end)
    bfs_time = round((time.time() - t1) * 1000, 2)

    t2 = time.time()
    astar_path = astar(maze, start, end)
    astar_time = round((time.time() - t2) * 1000, 2)

    return maze, start, end, bfs_path, astar_path, bfs_time, astar_time


def draw_button(rect, text, mouse):
    color = BUTTON_HOVER if rect.collidepoint(mouse) else BUTTON
    pygame.draw.rect(screen, color, rect, border_radius=10)
    label = small_font.render(text, True, TEXT)
    screen.blit(label, (rect.x + 15, rect.y + 10))


# ---------------- INIT DATA ----------------
maze, start, end, bfs_path, astar_path, bfs_time, astar_time = create_maze()
show_astar = False

bfs_btn = pygame.Rect(20, HEIGHT - 70, 120, 45)
astar_btn = pygame.Rect(160, HEIGHT - 70, 120, 45)
new_btn = pygame.Rect(300, HEIGHT - 70, 160, 45)

# ---------------- MAIN LOOP ----------------
running = True
while running:
    mouse = pygame.mouse.get_pos()
    screen.fill(BG)

    # Draw Maze
    for i in range(MAZE_SIZE):
        for j in range(MAZE_SIZE):
            color = PATH if maze[i][j] == 0 else WALL
            pygame.draw.rect(
                screen,
                color,
                (j * CELL_SIZE, i * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            )
            pygame.draw.rect(
                screen,
                GRID,
                (j * CELL_SIZE, i * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                1
            )

    # Draw Path
    current_path = astar_path if show_astar else bfs_path
    path_color = ASTAR_COLOR if show_astar else BFS_COLOR

    for x, y in current_path:
        pygame.draw.rect(
            screen,
            path_color,
            (y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

    # Start/End
    pygame.draw.rect(screen, START_COLOR,
                     (start[1] * CELL_SIZE, start[0] * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, END_COLOR,
                     (end[1] * CELL_SIZE, end[0] * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Header
    title = font.render("Maze Pathfinder Visualizer", True, TEXT)
    screen.blit(title, (WIDTH // 2 - 120, HEIGHT - 95))

    # Buttons
    draw_button(bfs_btn, "Show BFS", mouse)
    draw_button(astar_btn, "Show A*", mouse)
    draw_button(new_btn, "Generate New", mouse)

    # Timing Info
    bfs_label = small_font.render(f"BFS: {bfs_time} ms", True, BFS_COLOR)
    astar_label = small_font.render(f"A*: {astar_time} ms", True, ASTAR_COLOR)

    screen.blit(bfs_label, (500, HEIGHT - 65))
    screen.blit(astar_label, (500, HEIGHT - 35))

    pygame.display.flip()

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if bfs_btn.collidepoint(mouse):
                show_astar = False
            elif astar_btn.collidepoint(mouse):
                show_astar = True
            elif new_btn.collidepoint(mouse):
                maze, start, end, bfs_path, astar_path, bfs_time, astar_time = create_maze()

pygame.quit()