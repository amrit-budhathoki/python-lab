# Title: Taxicab Number Explorer

# Finds "taxicab numbers" - numbers that can be expressed as the sum of two cubes
# in multiple different ways. This is a famous math curiosity; the smallest taxicab
# number (1729) is known as the Hardy-Ramanujan number from a famous anecdote.

def find_taxicab_numbers(limit=2000, max_ways=5):
    """Find numbers expressible as sum of two cubes in multiple ways."""
    cube_sums = {}
    
    # Generate all pairs (a,b) where a³ + b³ ≤ limit
    max_base = int(limit ** (1/3)) + 1
    for a in range(1, max_base):
        for b in range(a, max_base):
            cube_sum = a**3 + b**3
            if cube_sum <= limit:
                if cube_sum not in cube_sums:
                    cube_sums[cube_sum] = []
                cube_sums[cube_sum].append((a, b))
    
    # Filter for taxicab numbers (expressible in 2+ ways)
    taxicab = {num: ways for num, ways in cube_sums.items() if len(ways) >= 2}
    
    return taxicab

def print_taxicabs(taxicab_dict):
    """Display taxicab numbers with their representations."""
    for num in sorted(taxicab_dict.keys())[:10]:
        ways = taxicab_dict[num]
        print(f"\n{num} (Taxicab #{len([x for x in sorted(taxicab_dict.keys()) if x <= num and len(taxicab_dict[x]) >= 2])})")
        for a, b in ways:
            print(f"  {a}³ + {b}³ = {a**3} + {b**3}")

print("=" * 50)
print("TAXICAB NUMBER EXPLORER")
print("=" * 50)
print("\nSearching for numbers expressible as sum of two cubes...")
print("in multiple ways (magic of the Hardy-Ramanujan number!):\n")

taxicabs = find_taxicab_numbers(limit=100000)
print_taxicabs(taxicabs)

print("\n" + "=" * 50)
print(f"Found {len(taxicabs)} taxicab numbers up to 100,000")
print("=" * 50)
