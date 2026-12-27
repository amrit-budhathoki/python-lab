# Title: Lorenz Attractor 3D Projection
# Visualizes the famous chaotic Lorenz system by computing its trajectory
# and projecting it onto a 2D terminal. The butterfly-like pattern emerges
# from simple differential equations, showing how sensitive systems amplify
# tiny differences into wildly different behaviors—true chaos in action!

import math
import time

def lorenz_step(x, y, z, dt=0.01):
    """Compute one step of the Lorenz system"""
    sigma, rho, beta = 10.0, 28.0, 8.0/3.0
    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z
    return x + dx*dt, y + dy*dt, z + dz*dt

def project_to_2d(x, y, z):
    """Project 3D coordinates to 2D screen space"""
    scale = 40 / (z + 50)
    sx = int(40 + x * scale)
    sy = int(12 + y * scale * 0.6)
    return sx, sy

def main():
    width, height = 80, 25
    canvas = [[' ' for _ in range(width)] for _ in range(height)]
    
    # Initialize starting point
    x, y, z = 0.1, 0.1, 0.1
    
    # Compute Lorenz trajectory
    for step in range(2000):
        # Update position
        x, y, z = lorenz_step(x, y, z)
        
        # Project to 2D and plot
        if step > 100:  # Skip transient behavior
            sx, sy = project_to_2d(x, y, z)
            if 0 <= sx < width and 0 <= sy < height:
                # Use different characters based on z-coordinate for depth effect
                if z > 25:
                    char = '█'
                elif z > 15:
                    char = '▓'
                elif z > 5:
                    char = '▒'
                else:
                    char = '░'
                canvas[sy][sx] = char
    
    # Clear screen and display
    print('\033[2J\033[H')
    print('═' * width)
    for row in canvas:
        print('║' + ''.join(row) + '║')
    print('═' * width)
    print('Lorenz Attractor: Deterministic Chaos Visualized')
    print('The butterfly wings emerge from pure mathematics!')

if __name__ == '__main__':
    main()
