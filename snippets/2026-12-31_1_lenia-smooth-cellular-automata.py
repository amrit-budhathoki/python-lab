# Title: Lenia Smooth Cellular Automata
# A continuous cellular automaton that simulates smooth, blob-like creatures evolving on a toroidal grid.
# Lenia uses kernel-based neighborhood rules creating mesmerizing self-organizing patterns more lifelike than Conway's Game of Life.

import math

WIDTH, HEIGHT = 60, 20
STEPS = 100
KERNEL_RADIUS = 5

def gaussian_kernel(x, y, radius):
    dist_sq = x*x + y*y
    return math.exp(-dist_sq / (2 * radius * radius))

def create_kernel(radius):
    kernel = []
    for y in range(-radius, radius + 1):
        row = []
        for x in range(-radius, radius + 1):
            row.append(gaussian_kernel(x, y, radius))
        kernel.append(row)
    return kernel

def initialize_grid():
    grid = [[0.0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for y in range(HEIGHT // 3, 2 * HEIGHT // 3):
        for x in range(WIDTH // 3, 2 * WIDTH // 3):
            grid[y][x] = 0.5 + 0.3 * math.sin(x * 0.1) * math.cos(y * 0.1)
    return grid

def apply_kernel(grid, kernel, y, x):
    radius = len(kernel) // 2
    total = 0.0
    for ky in range(-radius, radius + 1):
        for kx in range(-radius, radius + 1):
            ny = (y + ky) % HEIGHT
            nx = (x + kx) % WIDTH
            total += grid[ny][nx] * kernel[ky + radius][kx + radius]
    return total / ((2 * radius + 1) ** 2)

def growth_function(u):
    mu, sigma = 0.15, 0.015
    return 2 * math.exp(-(u - mu) ** 2 / (2 * sigma ** 2)) - 1

def step(grid, kernel):
    new_grid = [[0.0 for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for y in range(HEIGHT):
        for x in range(WIDTH):
            u = apply_kernel(grid, kernel, y, x)
            growth = growth_function(u)
            new_grid[y][x] = max(0.0, min(1.0, grid[y][x] + 0.1 * growth))
    return new_grid

def render(grid):
    chars = " ·•◉█"
    for row in grid:
        line = ""
        for cell in row:
            idx = min(len(chars) - 1, int(cell * len(chars)))
            line += chars[idx]
        print(line)

grid = initialize_grid()
kernel = create_kernel(KERNEL_RADIUS)

print("\033[2J\033[H")
for step_num in range(STEPS):
    if step_num % 5 == 0:
        print(f"\n--- Step {step_num} ---")
        render(grid)
    grid = step(grid, kernel)
