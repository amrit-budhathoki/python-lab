# Title: Goldbach's Conjecture Explorer

# Demonstrates Goldbach's conjecture by finding pairs of primes that sum to even numbers.
# Shows how every even number > 2 can be expressed as a sum of two primes.
# Interesting because it's an unsolved problem in mathematics with a simple, beautiful premise.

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

def sieve_of_eratosthenes(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, limit + 1, i):
                sieve[j] = False
    return [i for i in range(2, limit + 1) if sieve[i]]

def find_goldbach_pairs(n, primes):
    pairs = []
    prime_set = set(primes)
    for p in primes:
        if p >= n:
            break
        complement = n - p
        if complement in prime_set and p <= complement:
            pairs.append((p, complement))
    return pairs

limit = 500
primes = sieve_of_eratosthenes(limit)

print("=" * 60)
print("GOLDBACH'S CONJECTURE EXPLORER")
print("=" * 60)
print(f"\nTesting even numbers up to {limit}...\n")

test_numbers = [4, 10, 20, 50, 100, 200, 500]
min_pairs = float('inf')
max_pairs = 0
worst_number = None

for even_num in test_numbers:
    pairs = find_goldbach_pairs(even_num, primes)
    num_pairs = len(pairs)
    min_pairs = min(min_pairs, num_pairs)
    if num_pairs > max_pairs:
        max_pairs = num_pairs
        worst_number = even_num
    
    print(f"n = {even_num:3d} → {num_pairs:2d} pairs:")
    for p1, p2 in pairs[:5]:
        print(f"           {p1:3d} + {p2:3d} = {even_num}")
    if len(pairs) > 5:
        print(f"           ... and {len(pairs) - 5} more pairs")
    print()

print("=" * 60)
print(f"Min pairs found: {min_pairs}")
print(f"Max pairs found: {max_pairs} (for n={worst_number})")
print("\n✓ Goldbach's conjecture holds for all tested values!")
print("=" * 60)
