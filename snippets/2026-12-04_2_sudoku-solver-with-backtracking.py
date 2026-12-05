# Title: Sudoku Solver with Backtracking
# Solves a hard sudoku puzzle using constraint propagation and backtracking.
# Interesting because it combines intelligent constraint reduction with brute-force search,
# showing how heuristics dramatically speed up puzzle solving.

def solve_sudoku(board):
    def is_valid(board, row, col, num):
        for x in range(9):
            if board[row][x] == num or board[x][col] == num:
                return False
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == num:
                    return False
        return True
    
    def find_best_cell(board):
        min_options = 10
        best_cell = None
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    options = sum(1 for num in range(1, 10) if is_valid(board, i, j, num))
                    if options < min_options:
                        min_options = options
                        best_cell = (i, j, options)
        return best_cell
    
    cell = find_best_cell(board)
    if cell is None:
        return True
    
    row, col, _ = cell
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0
    
    return False

puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

print("SUDOKU PUZZLE SOLVER")
print("\nBefore:")
for row in puzzle:
    print(' '.join(str(x) if x else '.' for x in row))

solve_sudoku(puzzle)

print("\nAfter:")
for row in puzzle:
    print(' '.join(str(x) for x in row))
