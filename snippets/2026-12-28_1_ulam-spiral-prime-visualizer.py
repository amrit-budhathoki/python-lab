# Title: Ulam Spiral Prime Visualizer

# This program generates an Ulam spiral, a fascinating visualization where integers
# are arranged in a spiral pattern and primes are marked. It reveals mysterious
# diagonal and linear patterns in prime distribution that mathematicians still don't
# fully understand. The result looks like a strange treasure map of number theory!

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def generate_ulam_spiral(size):
    grid = [[0] * size for _ in range(size)]
    x, y = size // 2, size // 2
    grid[y][x] = 1
    num = 2
    steps = 1
    
    while num <= size * size:
        for _ in range(2):
            for _ in range(steps):
                if num > size * size:
                    return grid
                x += 1
                if 0 <= x < size and 0 <= y < size:
                    grid[y][x] = num
                num += 1
            x, y = x - 1, y - 1
            steps += 1
    
    return grid

def visualize_spiral(size=41):
    grid = generate_ulam_spiral(size)
    
    print("\n" + "="*size)
    print("ULAM SPIRAL - Primes marked with ◆")
    print("="*size + "\n")
    
    for row in grid:
        line = ""
        for num in row:
            if is_prime(num):
                line += "◆ "
            else:
                line += "· "
        print(line)
    
    prime_count = sum(1 for row in grid for num in row if is_prime(num))
    total_count = size * size
    
    print("\n" + "="*size)
    print(f"Primes found: {prime_count}/{total_count} ({100*prime_count/total_count:.1f}%)")
    print("Notice the mysterious diagonal and line patterns!")
    print("="*size + "\n")

visualize_spiral()
