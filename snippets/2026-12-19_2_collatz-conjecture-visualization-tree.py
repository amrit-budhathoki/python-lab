# Title: Collatz Conjecture Visualization Tree

# This program explores the Collatz conjecture by building a tree of numbers that
# reach a given target, working backwards. It's fascinating because the conjecture
# (all numbers eventually reach 1) remains unproven, and working backwards reveals
# the hidden structure of these sequences.

def reverse_collatz(n, depth=0, max_depth=5):
    """Find all numbers that reach n in one Collatz step, recursively."""
    if depth > max_depth:
        return []
    
    results = [(n, depth)]
    
    # Reverse of n = 2n (always works: 2n -> n)
    results.extend(reverse_collatz(2 * n, depth + 1, max_depth))
    
    # Reverse of n = (3n + 1) only if (n - 1) divisible by 3 and result is odd
    if n > 1 and (n - 1) % 3 == 0:
        prev = (n - 1) // 3
        if prev % 2 == 1:  # Must be odd to be valid predecessor
            results.extend(reverse_collatz(prev, depth + 1, max_depth))
    
    return results

def print_tree(n, max_depth=4):
    """Print a tree of predecessors leading to n."""
    nodes = reverse_collatz(n, max_depth=max_depth)
    nodes.sort(key=lambda x: (x[1], x[0]))
    
    print(f"\n🌳 Reverse Collatz Tree for {n} (max depth: {max_depth})")
    print("=" * 50)
    
    current_depth = -1
    for num, depth in nodes:
        if depth != current_depth:
            current_depth = depth
            print(f"\n📍 Depth {depth}:")
        
        indent = "  " * depth
        print(f"{indent}└─ {num}", end="")
        
        # Show the forward step
        if num != n or depth == 0:
            if num % 2 == 0:
                next_val = num // 2
            else:
                next_val = 3 * num + 1
            print(f" → {next_val}", end="")
        print()

def forward_collatz(n):
    """Show forward Collatz sequence from n."""
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence

def analyze_number(n):
    """Analyze a number's Collatz properties."""
    forward = forward_collatz(n)
    max_val = max(forward)
    
    print(f"\n🔍 Collatz Analysis for {n}")
    print("=" * 50)
    print(f"Steps to reach 1: {len(forward) - 1}")
    print(f"Maximum value reached: {max_val}")
    print(f"Sequence: {' → '.join(map(str, forward[:10]))}", end="")
    if len(forward) > 10:
        print(f" → ... → 1")
    else:
        print()

# Main program
if __name__ == "__main__":
    test_numbers = [27, 42, 7]
    
    print("✨ Collatz Conjecture Curiosity Explorer ✨")
    print("Working backwards to find predecessors...\n")
    
    for num in test_numbers:
        analyze_number(num)
        print_tree(num, max_depth=3)
    
    print("\n" + "=" * 50)
    print("💡 Why this is interesting:")
    print("Every number seems to reach 1, but we can't prove it!")
    print("The backward tree shows the structure of this mystery.")
