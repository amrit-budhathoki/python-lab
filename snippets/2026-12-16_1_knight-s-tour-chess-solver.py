# Title: Knight's Tour Chess Solver

# A classic backtracking algorithm that finds a path for a knight to visit
# every square on a chessboard exactly once. Watch it explore dead ends and
# discover a complete tour - a beautiful example of constraint satisfaction!

def print_board(board, size):
    for row in board:
        print(' '.join(f'{x:2d}' if x != -1 else ' .' for x in row))
    print()

def is_valid(x, y, board, size):
    return 0 <= x < size and 0 <= y < size and board[x][y] == -1

def get_neighbors(x, y, board, size):
    moves = [(2,1), (2,-1), (-2,1), (-2,-1), (1,2), (1,-2), (-1,2), (-1,-2)]
    neighbors = []
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, board, size):
            count = sum(1 for ddx, ddy in moves 
                       if is_valid(nx + ddx, ny + ddy, board, size))
            neighbors.append((count, nx, ny))
    return sorted(neighbors)

def solve_tour(board, x, y, move_count, size, max_steps):
    board[x][y] = move_count
    
    if move_count == size * size - 1:
        return True
    
    if move_count % (size * 2) == 0 and move_count > 0:
        print(f"Move {move_count}/{size * size - 1}:")
        print_board(board, size)
    
    if move_count > max_steps:
        return False
    
    for _, nx, ny in get_neighbors(x, y, board, size):
        if solve_tour(board, nx, ny, move_count + 1, size, max_steps):
            return True
    
    board[x][y] = -1
    return False

def find_knight_tour(size=5):
    board = [[-1 for _ in range(size)] for _ in range(size)]
    print(f"Finding Knight's Tour on {size}x{size} board using backtracking...")
    print("Using Warnsdorff's heuristic (visit squares with fewest onward moves)\n")
    
    if solve_tour(board, 0, 0, 0, size, size * size * 2):
        print(f"SUCCESS! Complete tour found:")
        print_board(board, size)
        return True
    else:
        print("No tour found with backtracking limit reached.")
        return False

find_knight_tour(5)
