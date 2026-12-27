# Title: Orbital Mechanics Dance
# Simulates planets orbiting a star using Newtonian gravity. Watch as bodies move in elliptical orbits, demonstrating how gravitational forces create stable orbital patterns in real-time ASCII visualization.

import math
import time

class Body:
    def __init__(self, x, y, vx, vy, mass, char):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.mass = mass
        self.char = char
        self.ax, self.ay = 0, 0

def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def simulate_step(bodies, dt=0.05):
    # Reset accelerations
    for b in bodies:
        b.ax, b.ay = 0, 0
    
    # Calculate gravitational forces
    G = 0.5
    for i, b1 in enumerate(bodies):
        for b2 in bodies[i+1:]:
            d = distance(b1.x, b1.y, b2.x, b2.y)
            if d < 0.5:
                d = 0.5
            
            force = G * b1.mass * b2.mass / (d * d + 0.1)
            ax = force * (b2.x - b1.x) / d / b1.mass
            ay = force * (b2.y - b1.y) / d / b1.mass
            
            b1.ax += ax
            b1.ay += ay
            b2.ax -= ax * b1.mass / b2.mass
            b2.ay -= ay * b1.mass / b2.mass
    
    # Update velocities and positions
    for b in bodies:
        b.vx += b.ax * dt
        b.vy += b.ay * dt
        b.x += b.vx * dt
        b.y += b.vy * dt

def render(bodies, width=60, height=25):
    grid = [[' ' for _ in range(width)] for _ in range(height)]
    
    for b in bodies:
        xi, yi = int(b.x), int(b.y)
        if 0 <= xi < width and 0 <= yi < height:
            grid[yi][xi] = b.char
    
    for row in grid:
        print(''.join(row))

# Create solar system
sun = Body(30, 12, 0, 0, 10, '●')
planet1 = Body(45, 12, 0, -1.5, 1, '◎')
planet2 = Body(20, 12, 0, 2.2, 0.8, '○')

bodies = [sun, planet1, planet2]

print("Orbital Mechanics Simulation")
print("=" * 60)

for step in range(300):
    if step % 10 == 0:
        render(bodies)
        print()
    
    simulate_step(bodies)
    time.sleep(0.02)

print("Simulation complete!")
