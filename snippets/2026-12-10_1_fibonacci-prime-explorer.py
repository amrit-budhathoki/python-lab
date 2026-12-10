# Title: Fibonacci Prime Explorer

# This program finds prime numbers within the Fibonacci sequence and visualizes
# patterns in their distribution. It's interesting because Fibonacci primes are
# rare and their indices follow unexpected patterns - only Fibonacci numbers at
# prime indices (and a few exceptions) tend to be prime themselves!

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

def generate_fibonacci(limit):
    fibs = []
    a, b = 0, 1
    while b <= limit:
        fibs.append((len(fibs), b))
        a, b = b, a + b
    return fibs

def main():
    limit = 10**6
    fibonacci_seq = generate_fibonacci(limit)
    
    print("╔════════════════════════════════════════════╗")
    print("║     FIBONACCI PRIME EXPLORER v1.0          ║")
    print("╚════════════════════════════════════════════╝\n")
    
    fib_primes = []
    for idx, fib_num in fibonacci_seq:
        if is_prime(fib_num):
            fib_primes.append((idx, fib_num))
    
    print(f"Total Fibonacci numbers up to {limit:,}: {len(fibonacci_seq)}")
    print(f"Fibonacci primes found: {len(fib_primes)}\n")
    
    print("┌─ Fibonacci Prime List ─────────────────────┐")
    for idx, fib_num in fib_primes:
        bar_length = min(30, len(str(fib_num)) // 2)
        bar = "█" * bar_length
        print(f"│ F({idx:2d}) = {fib_num:>12,}  {bar}")
    print("└────────────────────────────────────────────┘\n")
    
    if fib_primes:
        indices = [idx for idx, _ in fib_primes]
        print("Prime indices pattern:")
        for idx in indices:
            status = "✓ PRIME" if is_prime(idx) else "✗ composite"
            print(f"  Index {idx:2d}: {status}")
    
    print("\n╔════════════════════════════════════════════╗")
    print("║ Interesting fact: Most Fibonacci primes    ║")
    print("║ occur at prime indices! But not all index  ║")
    print("║ primes yield Fibonacci primes (e.g., F(5)  ║")
    print("║ = 5 is prime, but F(11) = 89 is prime too!)║")
    print("╚════════════════════════════════════════════╝")

if __name__ == "__main__":
    main()
