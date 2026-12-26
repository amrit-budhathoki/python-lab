# Title: Lenia - Smooth Cellular Automata
# A continuous version of cellular automata that creates organic, lifelike patterns
# using smooth kernels instead of discrete rules. Watch virtual "creatures" evolve!

import math

WIDTH, HEIGHT = 60, 20
GENERATIONS = 200
grid = [[0.0] * WIDTH for _ in range(HEIGHT)]

# Initialize with random seed
import random
random.seed(42)
for i in range(HEIGHT):
    for j in range(WIDTH):
        grid[i][j] = random.random() * 0.5

def gaussian_kernel(dist_sq, radius_sq):
    """Smooth exponential kernel for neighborhood influence"""
    if dist_sq > radius_sq:
        return 0.0
    return math.exp(-dist_sq / (2 * radius_sq))

def growth_function(u):
    """Sigmoid-like function that determines if a cell grows or dies"""
    return 2 * math.exp(-((u - 0.15) ** 2) / 0.01) - 1

def step():
    """Update grid using Lenia rules"""
    new_grid = [[0.0] * WIDTH for _ in range(HEIGHT)]
    radius = 6
    radius_sq = radius ** 2
    
    for i in range(HEIGHT):
        for j in range(WIDTH):
            # Calculate neighborhood influence
            neighborhood_sum = 0.0
            count = 0
            
            for di in range(-radius, radius + 1):
                for dj in range(-radius, radius + 1):
                    dist_sq = di * di + dj * dj
                    if dist_sq <= radius_sq:
                        ni = (i + di) % HEIGHT
                        nj = (j + dj) % WIDTH
                        influence = gaussian_kernel(dist_sq, radius_sq)
                        neighborhood_sum += grid[ni][nj] * influence
                        count += 1
            
            # Normalize and apply growth function
            if count > 0:
                u = neighborhood_sum / count
                growth = growth_function(u)
                new_grid[i][j] = max(0.0, min(1.0, grid[i][j] + 0.1 * growth))
    
    return new_grid

def render():
    """Render grid as ASCII art"""
    chars = " .:-=+*%@#"
    for row in grid:
        line = ""
        for cell in row:
            idx = int(cell * (len(chars) - 1))
            line += chars[idx]
        print(line)
    print()

# Run simulation
for gen in range(GENERATIONS):
    if gen % 20 == 0:
        print(f"Generation {gen}")
        render()
    grid = step()

print("Final state:")
render()
