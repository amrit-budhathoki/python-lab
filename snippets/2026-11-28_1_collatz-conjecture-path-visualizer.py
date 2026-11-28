# Title: Collatz Conjecture Path Visualizer

# The Collatz conjecture: repeatedly apply n→n/2 (if even) or n→3n+1 (if odd).
# Every number should reach 1, but no one has proven it! We visualize the chaotic
# paths taken and find the number with the longest journey under 10,000.

def collatz_length(n):
    """Return the number of steps to reach 1."""
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps

def collatz_path(n, max_steps=20):
    """Return first max_steps of the Collatz sequence."""
    path = [n]
    for _ in range(max_steps):
        if n == 1:
            break
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        path.append(n)
    return path

# Find some interesting starting numbers
print("=" * 60)
print("COLLATZ CONJECTURE PATH EXPLORER")
print("=" * 60)

interesting = []
for start in range(1, 10001):
    length = collatz_length(start)
    interesting.append((length, start))

interesting.sort(reverse=True)

print("\n🏆 TOP 5 LONGEST PATHS:\n")
for rank, (length, start) in enumerate(interesting[:5], 1):
    path = collatz_path(start, 15)
    path_str = " → ".join(map(str, path))
    if len(path_str) > 70:
        path_str = path_str[:67] + "..."
    print(f"{rank}. n={start:5d}: {length:3d} steps")
    print(f"   {path_str}\n")

# Show some paths visually
print("=" * 60)
print("VISUAL PATH ANALYSIS\n")

test_numbers = [27, 77, 231]
for num in test_numbers:
    path = collatz_path(num, 25)
    max_val = max(path)
    
    print(f"Starting number: {num}")
    print(f"Peak value reached: {max_val}")
    print(f"Total steps to 1: {collatz_length(num)}\n")

# Interesting stats
all_lengths = [collatz_length(n) for n in range(1, 1001)]
print("=" * 60)
print(f"STATISTICS (n=1 to 1,000):")
print(f"Average path length: {sum(all_lengths) / len(all_lengths):.1f} steps")
print(f"Longest path: {max(all_lengths)} steps")
print(f"Shortest path: {min(all_lengths)} steps")
print("=" * 60)
