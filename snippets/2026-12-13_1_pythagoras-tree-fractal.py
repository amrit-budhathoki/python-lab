# Title: Pythagoras Tree Fractal

# Draws a recursive binary tree fractal where each branch splits at a right angle,
# creating a beautiful self-similar pattern that resembles a tree. Each level adds
# smaller branches, demonstrating how simple recursive rules create complex beauty.

def draw_tree(x, y, angle, depth, length, canvas):
    if depth == 0 or length < 0.5:
        return
    
    # Calculate endpoint of current branch
    import math
    rad = math.radians(angle)
    new_x = x + length * math.cos(rad)
    new_y = y + length * math.sin(rad)
    
    # Draw line using Bresenham's algorithm
    draw_line(int(x), int(y), int(new_x), int(new_y), canvas, '█')
    
    # Recursively draw left and right branches at 45-degree angles
    draw_tree(new_x, new_y, angle - 45, depth - 1, length * 0.7, canvas)
    draw_tree(new_x, new_y, angle + 45, depth - 1, length * 0.7, canvas)

def draw_line(x0, y0, x1, y1, canvas, char):
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x1 > x0 else -1
    sy = 1 if y1 > y0 else -1
    err = dx - dy
    
    while True:
        if 0 <= x0 < len(canvas[0]) and 0 <= y0 < len(canvas):
            canvas[y0][x0] = char
        
        if x0 == x1 and y0 == y1:
            break
        
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy

def main():
    width, height = 160, 50
    canvas = [[' ' for _ in range(width)] for _ in range(height)]
    
    # Start tree from bottom center, growing upward
    draw_tree(width // 2, height - 5, 90, 10, 20, canvas)
    
    # Print canvas
    for row in canvas:
        print(''.join(row))

if __name__ == '__main__':
    main()
