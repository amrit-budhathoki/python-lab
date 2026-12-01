# Title: Buffon's Needle Probability Estimator

# This program simulates Buffon's needle problem: randomly dropping needles on parallel lines
# and using the ratio of needles crossing lines to estimate π. It's fascinating because a
# geometric probability experiment can approximate a transcendental constant!

import random
import math

def simulate_buffon_needle(num_drops, needle_length=1.0, line_spacing=2.0):
    """
    Simulate Buffon's needle problem.
    - needle_length: length of the needle
    - line_spacing: distance between parallel lines
    - Returns estimated value of π
    """
    crosses = 0
    
    for _ in range(num_drops):
        # Random position of needle center (y-coordinate relative to nearest line)
        y = random.uniform(0, line_spacing / 2)
        
        # Random angle of needle (0 to π/2 due to symmetry)
        angle = random.uniform(0, math.pi / 2)
        
        # Distance from center to end of needle in y-direction
        half_length = needle_length / 2
        projection = half_length * math.sin(angle)
        
        # Check if needle crosses a line
        if y + projection >= line_spacing / 2:
            crosses += 1
    
    # Buffon's formula: P(cross) = (2 * L) / (π * D)
    # Therefore: π ≈ (2 * L * N) / (D * crosses)
    if crosses == 0:
        return None
    
    pi_estimate = (2 * needle_length * num_drops) / (line_spacing * crosses)
    return pi_estimate

# Run simulations with increasing needle counts
print("=" * 60)
print("BUFFON'S NEEDLE PROBLEM: Estimating π")
print("=" * 60)
print()

actual_pi = math.pi
needle_length = 1.0
line_spacing = 2.0

trials = [1000, 10000, 100000, 1000000]

for num_drops in trials:
    pi_est = simulate_buffon_needle(num_drops, needle_length, line_spacing)
    error = abs(pi_est - actual_pi)
    error_percent = (error / actual_pi) * 100
    
    print(f"Drops: {num_drops:>7} | π ≈ {pi_est:.6f} | Error: {error:.6f} ({error_percent:.3f}%)")

print()
print(f"Actual π: {actual_pi:.6f}")
print("=" * 60)
