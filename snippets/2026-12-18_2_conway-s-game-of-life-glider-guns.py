# Title: Conway's Game of Life Glider Guns

# A self-contained implementation of Conway's Game of Life that generates
# Gosper glider guns and watches them create an endless stream of gliders.
# Interesting because it demonstrates how simple local rules create
# complex, persistent emergent patterns that exhibit "lifelike" behavior.

import time

def create_grid(w, h):
    return [[False] * w for _ in range(h)]

def add_glider_gun(grid, x, y):
    gun = [
        "........................#...........",
        "......................#.#...........",
        "............##......##............##",
        "...........#...#....##............##",
        "##........#.....#...##...........",
        "##........#...#.##....#.#...........",
        "..........#.....#.......#...........",
        "...........#...#....................",
        "............##.....................",
    ]
    for gy, line in enumerate(gun):
        for gx, cell in enumerate(line):
            if cell == '#' and y + gy < len(grid) and x + gx < len(grid[0]):
                grid[y + gy][x + gx] = True

def step(grid):
    h, w = len(grid), len(grid[0])
    new_grid = create_grid(w, h)
    for y in range(h):
        for x in range(w):
            neighbors = sum(
                grid[(y + dy) % h][(x + dx) % w]
                for dy in [-1, 0, 1] for dx in [-1, 0, 1]
                if not (dy == 0 and dx == 0)
            )
            if grid[y][x]:
                new_grid[y][x] = neighbors in [2, 3]
            else:
                new_grid[y][x] = neighbors == 3
    return new_grid

def render(grid):
    return '\n'.join(
        ''.join('█' if cell else ' ' for cell in row)
        for row in grid
    )

def main():
    width, height = 100, 36
    grid = create_grid(width, height)
    add_glider_gun(grid, 5, 5)
    add_glider_gun(grid, 55, 15)
    
    for gen in range(80):
        print(f"\033[2J\033[H")
        print(f"Generation: {gen}")
        print(render(grid))
        grid = step(grid)
        time.sleep(0.05)

if __name__ == "__main__":
    main()
