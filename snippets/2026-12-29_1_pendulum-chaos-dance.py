# Title: Pendulum Chaos Dance
# Simulates multiple pendulums with slightly different initial angles to show chaotic sensitivity.
# Interesting because tiny differences in starting conditions lead to wildly different motion patterns.

import math
import time

def simulate_pendulum(angle, angular_vel, dt, gravity=9.81, length=1.0):
    """Update pendulum state using simple physics: a = -(g/L)*sin(θ)"""
    accel = -(gravity / length) * math.sin(angle)
    angular_vel += accel * dt
    angle += angular_vel * dt
    return angle, angular_vel

def render_pendulum(angle, width=40):
    """Convert angle to ASCII visualization"""
    x = int((math.sin(angle) + 1) * width / 2)
    x = max(0, min(width - 1, x))
    line = [' '] * width
    line[x] = '●'
    return ''.join(line)

def main():
    dt = 0.01
    num_steps = 300
    num_pendulums = 5
    
    # Initialize pendulums with slightly different starting angles
    base_angle = math.pi / 4
    pendulums = [
        (base_angle + i * 0.001, 0.0)  # angle, angular_velocity
        for i in range(num_pendulums)
    ]
    
    print("Pendulum Chaos Dance - Butterfly Effect in Action")
    print("=" * 50)
    time.sleep(1)
    
    for step in range(num_steps):
        # Update all pendulums
        new_pendulums = []
        for angle, ang_vel in pendulums:
            new_angle, new_vel = simulate_pendulum(angle, ang_vel, dt)
            new_pendulums.append((new_angle, new_vel))
        pendulums = new_pendulums
        
        # Render
        if step % 5 == 0:
            print(f"\nTime: {step * dt:.2f}s")
            for i, (angle, _) in enumerate(pendulums):
                bar = render_pendulum(angle)
                energy = 0.5 * (angle ** 2)  # Rough kinetic + potential energy
                print(f"P{i}: {bar} E={energy:.3f}")
        
        # Print convergence/divergence info every 60 steps
        if step % 60 == 0 and step > 0:
            angles = [a for a, _ in pendulums]
            spread = max(angles) - min(angles)
            print(f"  → Angle spread: {spread:.4f} (chaos indicator)")
    
    print("\n" + "=" * 50)
    print("Done! Notice how pendulums diverge despite tiny differences.")

if __name__ == "__main__":
    main()
