# Title: Tower of Hanoi Auto-Solver
# A self-playing solver for the Tower of Hanoi puzzle that moves disks between three pegs
# following the optimal recursive algorithm. Watch as it automatically solves the puzzle
# and displays the state after each move, revealing the elegant mathematical pattern.

import time

def hanoi(n, source, target, auxiliary, pegs, moves):
    if n == 1:
        disk = pegs[source].pop()
        pegs[target].append(disk)
        moves.append((source, target, disk))
        display_state(pegs, moves[-1])
        time.sleep(0.3)
    else:
        hanoi(n - 1, source, auxiliary, target, pegs, moves)
        disk = pegs[source].pop()
        pegs[target].append(disk)
        moves.append((source, target, disk))
        display_state(pegs, moves[-1])
        time.sleep(0.3)
        hanoi(n - 1, auxiliary, target, source, pegs, moves)

def display_state(pegs, last_move):
    print(f"\033[2J\033[H", end="")
    source, target, disk = last_move
    print(f"Move disk {disk} from Peg {source} to Peg {target}\n")
    
    max_height = max(len(p) for p in pegs)
    peg_names = ["A", "B", "C"]
    
    for level in range(max_height, 0, -1):
        for peg_idx in range(3):
            if len(pegs[peg_idx]) >= level:
                disk_size = pegs[peg_idx][level - 1]
                disk_visual = "[" + "=" * (disk_size * 2 - 1) + "]"
                print(f"{disk_visual:^15}", end=" ")
            else:
                print(f"{'|':^15}", end=" ")
        print()
    
    print("-" * 50)
    for name in peg_names:
        print(f"{name:^15}", end=" ")
    print(f"\nTotal moves: {len(moves)}\n")

n_disks = 4
pegs = [[i for i in range(n_disks, 0, -1)], [], []]
moves = []

print("Tower of Hanoi Auto-Solver")
print(f"Solving for {n_disks} disks...\n")
time.sleep(1)

display_state(pegs, (0, 0, 0))
time.sleep(0.5)

hanoi(n_disks, 0, 2, 1, pegs, moves)

print(f"\n✓ Puzzle solved in {len(moves)} moves!")
print(f"Optimal solution: {2**n_disks - 1} moves")
