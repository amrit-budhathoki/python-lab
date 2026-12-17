# Title: Gravity Well Particle Simulator
# Simulates particles falling into a gravity well, showing orbital mechanics and energy conservation in real-time ASCII visualization.

import math
import time

WIDTH, HEIGHT = 60, 20
particles = [
    {'x': 20.0, 'y': 5.0, 'vx': 3.0, 'vy': 0.0, 'char': '●'},
    {'x': 40.0, 'y': 8.0, 'vx': -2.5, 'vy': 1.0, 'char': '◆'},
    {'x': 30.0, 'y': 2.0, 'vx': 1.5, 'vy': 2.0, 'char': '★'},
]
center_x, center_y = WIDTH // 2, HEIGHT // 2
gravity = 0.3

def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def update_particles():
    for p in particles:
        dist = distance(p['x'], p['y'], center_x, center_y)
        if dist < 1:
            dist = 1
        
        # Calculate gravitational acceleration
        angle = math.atan2(center_y - p['y'], center_x - p['x'])
        acc = gravity / (dist ** 1.5)
        p['vx'] += acc * math.cos(angle)
        p['vy'] += acc * math.sin(angle)
        
        # Apply damping and update position
        p['vx'] *= 0.995
        p['vy'] *= 0.995
        p['x'] += p['vx']
        p['y'] += p['vy']
        
        # Bounce off edges
        if p['x'] < 1 or p['x'] > WIDTH - 1:
            p['vx'] *= -0.8
            p['x'] = max(1, min(WIDTH - 1, p['x']))
        if p['y'] < 1 or p['y'] > HEIGHT - 1:
            p['vy'] *= -0.8
            p['y'] = max(1, min(HEIGHT - 1, p['y']))

def render():
    grid = [['.' for _ in range(WIDTH)] for _ in range(HEIGHT)]
    
    # Draw gravity well center
    if 0 <= int(center_y) < HEIGHT and 0 <= int(center_x) < WIDTH:
        grid[int(center_y)][int(center_x)] = '●'
    
    # Draw particles
    for p in particles:
        x, y = int(p['x']), int(p['y'])
        if 0 <= y < HEIGHT and 0 <= x < WIDTH:
            grid[y][x] = p['char']
    
    print('\033[H\033[J', end='')  # Clear screen
    for row in grid:
        print(''.join(row))
    
    # Show stats
    total_energy = sum(0.5 * (p['vx']**2 + p['vy']**2) for p in particles)
    print(f"Energy: {total_energy:.2f}")

# Run simulation
for _ in range(200):
    update_particles()
    render()
    time.sleep(0.05)
