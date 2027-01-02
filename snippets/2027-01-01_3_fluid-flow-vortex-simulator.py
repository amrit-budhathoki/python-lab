# Title: Fluid Flow Vortex Simulator
# Simulates fluid flow around a rotating vortex core using simple physics.
# Particles orbit around a central vortex with realistic tangential and radial forces.
# Interesting because it demonstrates how circulation and pressure gradients create stable flow patterns.

import random
import math

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
    
    def distance_to(self, cx, cy):
        return math.sqrt((self.x - cx)**2 + (self.y - cy)**2)
    
    def update(self, cx, cy, vortex_strength, dt=0.1):
        dx = self.x - cx
        dy = self.y - cy
        r = math.sqrt(dx**2 + dy**2) + 0.1
        
        # Tangential velocity (circulation)
        tangent_x = -dy / r
        tangent_y = dx / r
        
        # Radial inward force (pressure gradient)
        radial_x = -dx / (r * r)
        radial_y = -dy / (r * r)
        
        # Combined forces
        ax = vortex_strength * tangent_x + radial_x * 5
        ay = vortex_strength * tangent_y + radial_y * 5
        
        self.vx += ax * dt
        self.vy += ay * dt
        
        # Damping
        self.vx *= 0.98
        self.vy *= 0.98
        
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        # Boundary wrapping
        if self.x < 0: self.x += 80
        if self.x >= 80: self.x -= 80
        if self.y < 0: self.y += 24
        if self.y >= 24: self.y -= 24

def render(particles, cx, cy):
    grid = [[' ' for _ in range(80)] for _ in range(24)]
    grid[int(cy)][int(cx)] = '◎'
    
    for p in particles:
        x, y = int(p.x), int(p.y)
        if 0 <= x < 80 and 0 <= y < 24:
            char = '·'
            if p.distance_to(cx, cy) < 5:
                char = '○'
            elif p.distance_to(cx, cy) < 10:
                char = '∘'
            grid[y][x] = char
    
    return '\n'.join(''.join(row) for row in grid)

random.seed(42)
particles = [Particle(random.uniform(15, 65), random.uniform(5, 19)) for _ in range(120)]
cx, cy = 40, 12

print('\033[2J\033[H')
for step in range(300):
    for p in particles:
        p.update(cx, cy, vortex_strength=1.5 + 0.3 * math.sin(step * 0.05))
    
    if step % 3 == 0:
        print('\033[H' + render(particles, cx, cy))

print('\n✓ Vortex simulation complete!')
