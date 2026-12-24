# Title: Look-and-Say Sequence Visualizer

# Generate the Look-and-Say sequence (also called Morris number sequence)
# and display how it grows. Each term describes the previous term by counting
# consecutive digits. Interesting because it reveals fractal-like patterns
# and demonstrates how simple recursive descriptions create complexity.

def look_and_say(s):
    """Generate the next term in the look-and-say sequence."""
    result = []
    i = 0
    while i < len(s):
        digit = s[i]
        count = 1
        while i + count < len(s) and s[i + count] == digit:
            count += 1
        result.append(str(count) + digit)
        i += count
    return ''.join(result)

def analyze_sequence(start, iterations):
    """Generate and analyze the look-and-say sequence."""
    current = start
    print(f"Look-and-Say Sequence starting with '{start}':\n")
    
    for n in range(iterations):
        length = len(current)
        unique_digits = len(set(current))
        growth_ratio = length / len(look_and_say(current)) if n > 0 else 0
        
        # Display term with visualization
        display = current if len(current) <= 60 else current[:57] + "..."
        print(f"Term {n}: [{length:3d} chars, {unique_digits} unique] {display}")
        
        current = look_and_say(current)
    
    print(f"\nFinal term: {current}\n")
    return current

def find_patterns(sequence):
    """Look for interesting patterns in the sequence."""
    print("Pattern Analysis:")
    print(f"  Length: {len(sequence)}")
    print(f"  Unique digits: {sorted(set(sequence))}")
    
    # Count digit frequencies
    freq = {}
    for d in sequence:
        freq[d] = freq.get(d, 0) + 1
    
    print(f"  Most common digit: {max(freq, key=freq.get)} "
          f"(appears {max(freq.values())} times)")
    
    # Look for repeating patterns
    for pattern_len in range(1, min(6, len(sequence) // 2)):
        for i in range(len(sequence) - pattern_len):
            pattern = sequence[i:i + pattern_len]
            if sequence.count(pattern) >= 3:
                print(f"  Repeating pattern '{pattern}' found {sequence.count(pattern)} times")
                break

# Run three interesting starting points
print("=" * 70)
analyze_sequence("1", 8)

print("=" * 70)
analyze_sequence("22", 7)

print("=" * 70)
seq = analyze_sequence("3113", 6)
find_patterns(seq)

print("=" * 70)
print("Conway's insight: Every sequence eventually stabilizes to")
print("the same asymptotic growth rate (~1.303 digits per generation)!")
