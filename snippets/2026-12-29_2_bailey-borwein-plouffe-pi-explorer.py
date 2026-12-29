# Title: Bailey–Borwein–Plouffe Pi Explorer

# This program discovers fascinating patterns in pi's digits by computing them
# using the BBP formula, which can calculate hexadecimal digits of pi without
# computing all previous digits. We'll search for interesting patterns like
# repeated sequences and prime-indexed occurrences, showcasing pi's mystique.

def compute_pi_digit(n):
    """Compute the nth hexadecimal digit of pi using Bailey-Borwein-Plouffe formula"""
    s = 0.0
    for k in range(n + 1):
        ak = 8 * k + 1
        bk = 8 * k + 4
        ck = 8 * k + 5
        dk = 8 * k + 6
        s += (1.0/(16**k)) * (4.0/ak - 2.0/bk - 1.0/ck - 1.0/dk)
    return s

def hex_digit_at_position(n):
    """Extract the nth hex digit of pi's fractional part"""
    s = compute_pi_digit(n)
    s = s - int(s)
    return int(16 * s)

def find_patterns():
    """Hunt for interesting patterns in pi's hex digits"""
    print("🥧 Bailey-Borwein-Plouffe Pi Explorer 🥧\n")
    
    # Compute first 100 hex digits of pi
    digits = []
    for i in range(100):
        d = hex_digit_at_position(i)
        digits.append(d)
    
    hex_string = ''.join(format(d, 'x') for d in digits)
    print(f"First 100 hex digits of π (fractional part):")
    print(hex_string)
    print()
    
    # Find repeating sequences
    print("🔍 Looking for repeating 3-digit patterns...")
    patterns = {}
    for i in range(len(hex_string) - 2):
        pattern = hex_string[i:i+3]
        if pattern not in patterns:
            patterns[pattern] = []
        patterns[pattern].append(i)
    
    repeats = {p: pos for p, pos in patterns.items() if len(pos) > 1}
    if repeats:
        for pattern, positions in sorted(repeats.items())[:5]:
            print(f"  '{pattern}' found at positions: {positions}")
    print()
    
    # Find longest run of same digit
    print("🎯 Longest consecutive digit runs...")
    max_run_digit = None
    max_run_len = 0
    current_digit = hex_string[0]
    current_len = 1
    
    for i in range(1, len(hex_string)):
        if hex_string[i] == current_digit:
            current_len += 1
        else:
            if current_len > max_run_len:
                max_run_len = current_len
                max_run_digit = current_digit
            current_digit = hex_string[i]
            current_len = 1
    
    if max_run_len > 1:
        print(f"  Digit '{max_run_digit}' repeats {max_run_len} times")
    print()
    
    # Digital root curiosity
    print("🔢 Digital sum patterns...")
    digit_sum = sum(digits) % 16
    digit_sum_hex = format(digit_sum, 'x')
    print(f"  Sum of first 100 hex digits mod 16: {digit_sum_hex}")
    print()
    
    # Show some interesting subsequences
    print("✨ Interesting hex substrings:")
    for i in range(min(10, len(hex_string) - 5)):
        substring = hex_string[i:i+6]
        if substring.count(substring[0]) >= 4:  # Mostly same digit
            print(f"  Position {i}: {substring}")

find_patterns()
