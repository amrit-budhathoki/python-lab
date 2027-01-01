# Title: Wireworld Logic Gates
# Wireworld is a cellular automaton that simulates electron flow through wires.
# This implementation creates a simple AND gate and runs it for 30 generations,
# displaying how electrons (moving particles) interact - interesting because it
# shows how complex logic can emerge from simple local rules.

def step(grid, h, w):
    new = [row[:] for row in grid]
    for i in range(h):
        for j in range(w):
            cell = grid[i][j]
            neighbors = sum(grid[ni][nj] == 2 for ni in range(max(0,i-1), min(h,i+2)) 
                          for nj in range(max(0,j-1), min(w,j+2)) if (ni,nj) != (i,j))
            
            if cell == 0:
                new[i][j] = 0
            elif cell == 1:
                new[i][j] = 2
            elif cell == 2:
                new[i][j] = 3
            elif cell == 3:
                new[i][j] = 0
            elif cell == 4 and neighbors in (1, 2):
                new[i][j] = 2
            else:
                new[i][j] = 4
    return new

def display(grid):
    chars = {0: '·', 1: '○', 2: '●', 3: '◐', 4: '─'}
    for row in grid:
        print(''.join(chars.get(c, '?') for c in row))

h, w = 12, 30
grid = [[0]*w for _ in range(h)]

for j in range(5, 25):
    grid[3][j] = 4
    grid[6][j] = 4

grid[3][10] = 1
grid[3][20] = 1
grid[6][15] = 1

for j in range(10, 25):
    grid[9][j] = 4

grid[3][10] = 1
for i in range(4, 9):
    grid[i][10] = 4
grid[9][10] = 1

for i in range(4, 9):
    grid[i][20] = 4
grid[9][20] = 1

print("Wireworld Logic Gate Simulation\n")
for gen in range(30):
    if gen % 5 == 0:
        print(f"Generation {gen}:")
        display(grid)
        print()
    grid = step(grid, h, w)

print("Final state:")
display(grid)
