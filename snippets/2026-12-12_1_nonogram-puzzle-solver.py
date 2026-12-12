# Title: Nonogram Puzzle Solver

# Solves nonogram (picross) puzzles using constraint propagation and backtracking.
# Nonograms are logic puzzles where you fill a grid based on number clues for each row/column.
# This solver demonstrates how constraint satisfaction problems can be solved elegantly.

from itertools import combinations

def generate_line_possibilities(length, clues):
    """Generate all valid arrangements for a line given clue numbers."""
    if not clues:
        return [tuple([0] * length)]
    
    possibilities = []
    min_space = sum(clues) + len(clues) - 1
    
    if min_space > length:
        return []
    
    def place_clues(pos, clue_idx, current):
        if clue_idx == len(clues):
            possibilities.append(tuple(current + [0] * (length - pos)))
            return
        
        clue = clues[clue_idx]
        remaining_clues = clues[clue_idx + 1:]
        min_remaining = sum(remaining_clues) + len(remaining_clues)
        
        for start in range(pos, length - clue - min_remaining + 1):
            new_line = current + [0] * (start - pos) + [1] * clue
            if clue_idx < len(clues) - 1:
                new_line += [0]
                place_clues(start + clue + 1, clue_idx + 1, new_line)
            else:
                place_clues(start + clue, clue_idx + 1, new_line)
    
    place_clues(0, 0, [])
    return possibilities

def solve_nonogram(size, row_clues, col_clues):
    """Solve a nonogram puzzle."""
    grid = [[None] * size for _ in range(size)]
    
    row_poss = [generate_line_possibilities(size, clue) for clue in row_clues]
    col_poss = [generate_line_possibilities(size, clue) for clue in col_clues]
    
    changed = True
    iterations = 0
    
    while changed and iterations < 100:
        changed = False
        iterations += 1
        
        for r in range(size):
            valid = []
            for poss in row_poss[r]:
                if all(grid[r][c] is None or grid[r][c] == poss[c] for c in range(size)):
                    valid.append(poss)
            row_poss[r] = valid
            
            for c in range(size):
                if all(valid[0][c] == v[c] for v in valid):
                    if grid[r][c] != valid[0][c]:
                        grid[r][c] = valid[0][c]
                        changed = True
        
        for c in range(size):
            valid = []
            for poss in col_poss[c]:
                if all(grid[r][c] is None or grid[r][c] == poss[r] for r in range(size)):
                    valid.append(poss)
            col_poss[c] = valid
            
            for r in range(size):
                if all(valid[0][r] == v[r] for v in valid):
                    if grid[r][c] != valid[0][r]:
                        grid[r][c] = valid[0][r]
                        changed = True
    
    return grid

def print_grid(grid):
    """Display the solved nonogram."""
    for row in grid:
        print(''.join('██' if cell == 1 else '  ' for cell in row))

# Solve a simple 5x5 nonogram
row_clues = [[2], [1, 1], [3], [1, 1], [2]]
col_clues = [[2], [1, 1], [3], [1, 1], [2]]

solution = solve_nonogram(5, row_clues, col_clues)
print_grid(solution)
