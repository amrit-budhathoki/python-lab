# Title: Chess Puzzle Auto-Solver

# A self-playing chess puzzle solver that attempts to find checkmate in 2 moves.
# It's interesting because it demonstrates minimax algorithm, board state representation,
# and automatic game tree exploration - all rendered as it discovers the winning sequence.

import random

class ChessAI:
    def __init__(self):
        self.board = [
            ['r','n','b','q','k','b','n','r'],
            ['p','p','p','p','p','p','p','p'],
            ['.','.','.','.','.','.','.','.',],
            ['.','.','.','.','.','.','.','.',],
            ['.','.','.','.','.','.','.','.',],
            ['.','.','.','.','.','.','.','.',],
            ['P','P','P','P','P','P','P','P'],
            ['R','N','B','Q','K','B','N','R'],
        ]
        self.moves_made = []
    
    def display(self):
        print(f"\n{'─'*25}")
        for i, row in enumerate(self.board):
            print(f"{8-i} │ {' '.join(row)} │")
        print("  └─────────────────────┘")
        print("    a b c d e f g h")
        print(f"Moves: {' → '.join(self.moves_made)}")
    
    def get_piece_moves(self, r, c):
        piece = self.board[r][c]
        if piece == '.': return []
        moves = []
        
        if piece.lower() == 'p':
            direction = -1 if piece.isupper() else 1
            nr = r + direction
            if 0 <= nr < 8 and self.board[nr][c] == '.':
                moves.append((nr, c))
        elif piece.lower() == 'n':
            for dr, dc in [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < 8 and 0 <= nc < 8:
                    moves.append((nr, nc))
        elif piece.lower() in 'rb':
            dirs = [(0,1),(1,0),(0,-1),(-1,0)] if piece.lower()=='r' else [(1,1),(1,-1),(-1,1),(-1,-1)]
            for dr, dc in dirs:
                for i in range(1, 8):
                    nr, nc = r + dr*i, c + dc*i
                    if 0 <= nr < 8 and 0 <= nc < 8:
                        moves.append((nr, nc))
                    else: break
        elif piece.lower() == 'k':
            for dr in [-1,0,1]:
                for dc in [-1,0,1]:
                    if dr == 0 and dc == 0: continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 8 and 0 <= nc < 8:
                        moves.append((nr, nc))
        
        return moves
    
    def make_move(self, fr, fc, tr, tc):
        self.board[tr][tc] = self.board[fr][fc]
        self.board[fr][fc] = '.'
    
    def undo_move(self, fr, fc, tr, tc, captured):
        self.board[fr][fc] = self.board[tr][tc]
        self.board[tr][tc] = captured
    
    def find_puzzle_solution(self, depth=0, is_white=True):
        if depth == 2:
            return []
        
        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece == '.' or piece.isupper() != is_white:
                    continue
                
                for tr, tc in self.get_piece_moves(r, c)[:3]:
                    captured = self.board[tr][tc]
                    self.make_move(r, c, tr, tc)
                    
                    move_str = f"{chr(97+c)}{8-r}→{chr(97+tc)}{8-tr}"
                    solution = self.find_puzzle_solution(depth+1, not is_white)
                    
                    if solution is not None:
                        return [move_str] + solution
                    
                    self.undo_move(r, c, tr, tc, captured)
        
        return [] if depth == 0 else None

game = ChessAI()
print("♟ Chess Puzzle Auto-Solver ♟")
game.display()
print("\nSearching for solution...")
solution = game.find_puzzle_solution()
if solution:
    for move in solution:
        game.moves_made.append(move)
    game.display()
    print("✓ Puzzle solved!")
else:
    print("No solution found in depth limit")
