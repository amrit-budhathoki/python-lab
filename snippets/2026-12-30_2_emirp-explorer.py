# Title: Emirp Explorer
# Hunt for emirps (primes that become different primes when reversed) and visualize patterns
# This is interesting because emirps are rare and beautiful mathematical objects that combine
# number theory with digit manipulation, creating surprising chains and symmetries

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

def reverse_number(n):
    return int(str(n)[::-1])

def find_emirp_chains(start, depth=4):
    chains = []
    
    for num in range(start, start + 500):
        if not is_prime(num):
            continue
        
        rev = reverse_number(num)
        if rev == num or not is_prime(rev):
            continue
        
        chain = [num]
        current = rev
        
        for _ in range(depth):
            if current in chain:
                break
            chain.append(current)
            if not is_prime(current):
                break
            rev_current = reverse_number(current)
            if rev_current == current or not is_prime(rev_current):
                break
            current = rev_current
        
        if len(chain) > 2:
            chains.append(chain)
    
    return chains

def print_emirp_stats(chains):
    print("=" * 50)
    print("✨ EMIRP EXPLORER RESULTS ✨")
    print("=" * 50)
    print(f"\nFound {len(chains)} emirp chains!\n")
    
    for idx, chain in enumerate(chains[:10], 1):
        print(f"Chain {idx}: ", end="")
        print(" → ".join(map(str, chain)))
    
    if len(chains) > 10:
        print(f"\n... and {len(chains) - 10} more chains!")
    
    all_emirps = set()
    for chain in chains:
        all_emirps.update(chain)
    
    print(f"\nTotal unique emirp numbers: {len(all_emirps)}")
    print(f"Largest emirp found: {max(all_emirps)}")
    print(f"Smallest emirp found: {min(all_emirps)}")
    
    chain_lengths = [len(c) for c in chains]
    longest = max(chain_lengths) if chain_lengths else 0
    print(f"Longest chain length: {longest}")
    
    print("\n" + "=" * 50)
    print("Fun fact: Emirp is 'prime' spelled backwards!")
    print("=" * 50)

if __name__ == "__main__":
    emirp_chains = find_emirp_chains(10, depth=5)
    print_emirp_stats(emirp_chains)
