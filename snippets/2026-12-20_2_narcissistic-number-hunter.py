# Title: Narcissistic Number Hunter

# A narcissistic number (or Armstrong number) is a number that equals the sum of its own digits each raised to the power of the number of digits.
# For example, 153 = 1³ + 5³ + 3³. This program finds all narcissistic numbers up to a given size and displays their beautiful mathematical properties.

def is_narcissistic(n):
    """Check if a number is narcissistic"""
    digits = [int(d) for d in str(n)]
    num_digits = len(digits)
    return sum(d ** num_digits for d in digits) == n

def find_narcissistic_numbers(max_digits):
    """Find all narcissistic numbers up to max_digits digits"""
    narcissistic = []
    start = 1
    end = 10 ** max_digits
    
    for n in range(start, end):
        if is_narcissistic(n):
            narcissistic.append(n)
    
    return narcissistic

def display_narcissistic(n):
    """Display a narcissistic number with its decomposition"""
    digits = [int(d) for d in str(n)]
    num_digits = len(digits)
    terms = [f"{d}^{num_digits}" for d in digits]
    values = [d ** num_digits for d in digits]
    
    equation = " + ".join(terms)
    result = " + ".join(str(v) for v in values)
    
    print(f"{n} = {equation} = {result}")

print("🔢 Narcissistic Number Hunter 🔢\n")
print("Finding all narcissistic numbers up to 7 digits...\n")

narcissistic_numbers = find_narcissistic_numbers(7)

print(f"Found {len(narcissistic_numbers)} narcissistic numbers:\n")

for num in narcissistic_numbers:
    display_narcissistic(num)

print(f"\n✨ Total: {len(narcissistic_numbers)} narcissistic numbers exist!")
print(f"Interesting fact: There are exactly 88 narcissistic numbers in total,")
print(f"and the largest one is {narcissistic_numbers[-1]} with 39 digits!")
