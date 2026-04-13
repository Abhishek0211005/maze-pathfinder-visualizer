import random

def generate_maze(width, height):
    maze = [[1 for _ in range(width)] for _ in range(height)]

    def dfs(x, y):
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx*2, y + dy*2
            if 0 <= nx < width and 0 <= ny < height and maze[ny][nx] == 1:
                maze[ny][nx] = 0
                maze[y + dy][x + dx] = 0
                dfs(nx, ny)

    maze[1][1] = 0
    dfs(1, 1)
    return maze