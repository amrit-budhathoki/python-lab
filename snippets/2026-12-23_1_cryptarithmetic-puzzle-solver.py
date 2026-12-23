# Title: Cryptarithmetic Puzzle Solver

# Solves cryptarithmetic puzzles like SEND + MORE = MONEY by finding digit assignments
# where each letter maps to a unique digit (0-9) that satisfies the equation.
# Interesting because it uses constraint satisfaction and backtracking to explore
# a large search space efficiently.

from itertools import permutations

def solve_cryptarithmetic(equation):
    """
    Solves cryptarithmetic puzzles. Equation format: "SEND + MORE = MONEY"
    Returns the first valid solution found.
    """
    parts = equation.replace(" ", "").split("=")
    left_side = parts[0]
    result = parts[1]
    
    # Extract all unique letters
    letters = list(set(left_side + result))
    
    # Get leading letters (can't be 0)
    addends = left_side.split("+")
    leading_letters = set()
    for addend in addends:
        if len(addend) > 1:
            leading_letters.add(addend[0])
    if len(result) > 1:
        leading_letters.add(result[0])
    
    # Try all permutations of digits for the letters
    for perm in permutations(range(10), len(letters)):
        mapping = dict(zip(letters, perm))
        
        # Check leading letters constraint
        valid = True
        for letter in leading_letters:
            if mapping[letter] == 0:
                valid = False
                break
        
        if not valid:
            continue
        
        # Convert words to numbers using mapping
        def word_to_number(word):
            return int("".join(str(mapping[c]) for c in word))
        
        # Evaluate left side
        addend_values = [word_to_number(a) for a in addends]
        left_total = sum(addend_values)
        
        # Check if equation is satisfied
        result_value = word_to_number(result)
        
        if left_total == result_value:
            return mapping, equation, left_total
    
    return None, equation, None

# Classic puzzle
puzzles = [
    "SEND + MORE = MONEY",
    "CROSS + ROADS = DANGER",
    "DONALD + GERALD = ROBERT"
]

print("=" * 50)
print("CRYPTARITHMETIC PUZZLE SOLVER")
print("=" * 50)

for puzzle in puzzles:
    print(f"\nSolving: {puzzle}")
    mapping, equation, result = solve_cryptarithmetic(puzzle)
    
    if mapping:
        print(f"Solution found!")
        # Sort by letter for display
        for letter in sorted(mapping.keys()):
            print(f"  {letter} = {mapping[letter]}", end="   ")
        print()
        
        # Show the arithmetic
        addends = equation.replace(" ", "").split("=")[0].split("+")
        for addend in addends:
            value = int("".join(str(mapping[c]) for c in addend))
            print(f"  {addend:>6} = {value:>6}")
        print(f"  {'-' * 10}")
        result_word = equation.replace(" ", "").split("=")[1]
        print(f"  {result_word:>6} = {result:>6}")
    else:
        print("No solution found.")
