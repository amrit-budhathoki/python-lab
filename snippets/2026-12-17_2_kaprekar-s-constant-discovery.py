# Title: Kaprekar's Constant Discovery

# Kaprekar's routine: repeatedly sort digits descending minus ascending.
# For 4-digit numbers, all eventually reach 6174 (Kaprekar's constant) in at most 7 iterations.
# This program demonstrates the magic number and shows the journey for random starting numbers.

import random

def kaprekar_step(n, digits=4):
    """Perform one iteration of Kaprekar's routine."""
    s = str(n).zfill(digits)
    desc = int(''.join(sorted(s, reverse=True)))
    asc = int(''.join(sorted(s)))
    return desc - asc

def find_kaprekar_path(start, digits=4, max_iterations=10):
    """Find the path to Kaprekar's constant."""
    path = [start]
    current = start
    
    while current != 6174 and len(path) < max_iterations:
        current = kaprekar_step(current, digits)
        path.append(current)
    
    return path

def print_journey(start):
    """Print a single journey to Kaprekar's constant."""
    path = find_kaprekar_path(start)
    print(f"\nStarting with: {start}")
    for i, num in enumerate(path):
        s = str(num).zfill(4)
        desc = int(''.join(sorted(s, reverse=True)))
        asc = int(''.join(sorted(s)))
        if i == 0:
            print(f"  {num:4d}")
        else:
            print(f"  {desc} - {asc} = {num:4d}")
    
    if path[-1] == 6174:
        print(f"  ✓ Reached Kaprekar's constant in {len(path)-1} steps!")
    return len(path) - 1

print("=" * 50)
print("KAPREKAR'S CONSTANT: The Magic Number 6174")
print("=" * 50)
print("\nTesting with random 4-digit numbers:")

iterations_list = []
for _ in range(5):
    start = random.randint(1000, 9999)
    if start == 6174:
        start = 6173
    steps = print_journey(start)
    iterations_list.append(steps)

print("\n" + "=" * 50)
print("SUMMARY STATISTICS")
print("=" * 50)
print(f"Average iterations to reach 6174: {sum(iterations_list)/len(iterations_list):.1f}")
print(f"Maximum iterations needed: {max(iterations_list)}")
print(f"Minimum iterations needed: {min(iterations_list)}")
print("\nNote: 6174 is special because:")
print("  6174 → 7641 - 1467 = 6174 (it maps to itself!)")
print("  All 4-digit numbers eventually reach this constant.")
