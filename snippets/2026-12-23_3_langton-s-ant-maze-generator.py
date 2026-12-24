# Title: Langton's Ant Maze Generator
# Langton's Ant is a 2D cellular automaton where a simple ant following basic rules creates intricate maze-like patterns. It's fascinating because complex behavior emerges from minimal rules: turn right on black, turn left on white, flip the cell color, and move forward.

import os
import time

WIDTH, HEIGHT = 80, 30
GENERATIONS = 15000

grid = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
ant_x, ant_y = WIDTH // 2, HEIGHT // 2
direction = 0  # 0=up, 1=right, 2=down, 3=left

dx = [0, 1, 0, -1]
dy = [-1, 0, 1, 0]

for step in range(GENERATIONS):
    x, y = ant_x % WIDTH, ant_y % HEIGHT
    
    if grid[y][x] == 0:
        direction = (direction + 1) % 4
        grid[y][x] = 1
    else:
        direction = (direction - 1) % 4
        grid[y][x] = 0
    
    ant_x += dx[direction]
    ant_y += dy[direction]

os.system('clear' if os.name == 'posix' else 'cls')
print("Langton's Ant Maze Pattern")
print("=" * WIDTH)

for row in grid:
    line = ""
    for cell in row:
        line += "█" if cell == 1 else " "
    print(line)

print("=" * WIDTH)
print(f"Generated after {GENERATIONS} steps")
print(f"Ant final position: ({ant_x % WIDTH}, {ant_y % HEIGHT})")
print("Watch how simple rules create complex mazes!")
