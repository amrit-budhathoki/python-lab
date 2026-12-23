# Title: Spiral Galaxy Renderer

# Renders an animated spiral galaxy with rotating arms in ASCII art.
# Uses polar coordinates and trigonometry to create a hypnotic effect as stars
# orbit around the galactic center, demonstrating how simple math creates
# complex, beautiful visual patterns in the terminal.

import math
import time

def render_galaxy(frame):
    width, height = 80, 24
    canvas = [[' ' for _ in range(width)] for _ in range(height)]
    
    center_x, center_y = width // 2, height // 2
    
    # Generate stars in spiral pattern
    num_stars = 300
    for i in range(num_stars):
        # Spiral outward
        distance = (i / num_stars) * 15
        angle = (i / num_stars) * 8 * math.pi + frame * 0.15
        
        # Add rotation for spiral arms effect
        x = center_x + distance * math.cos(angle)
        y = center_y + distance * math.sin(angle) * 0.5  # Compress vertically
        
        # Add some orbital perturbation
        orbit_angle = frame * 0.05 + i * 0.1
        x += 2 * math.cos(orbit_angle)
        y += 1 * math.sin(orbit_angle)
        
        x, y = int(x), int(y)
        
        # Place star if within bounds
        if 0 <= x < width and 0 <= y < height:
            brightness = int((distance / 15) * 3)
            chars = ['.', '*', '●'][brightness]
            canvas[y][x] = chars
    
    # Add galactic core
    if 0 <= center_x < width and 0 <= center_y < height:
        canvas[center_y][center_x] = '◉'
    
    # Render canvas
    print('\033[2J\033[H')  # Clear screen
    for row in canvas:
        print(''.join(row))
    print(f"\nFrame: {frame}")

# Animate galaxy
for frame in range(120):
    render_galaxy(frame)
    time.sleep(0.05)

print("\n✨ Galaxy simulation complete!")
