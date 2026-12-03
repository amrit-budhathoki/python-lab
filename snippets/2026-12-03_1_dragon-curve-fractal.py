# Title: Dragon Curve Fractal

# Draws the famous Dragon Curve fractal using text characters.
# The Dragon Curve is a continuous fractal that emerges from a simple
# recursive rule and creates a beautiful, intricate pattern that resembles
# a dragon. This version renders it as ASCII art by computing coordinates
# and drawing them on a 2D grid.

def dragon_curve(order):
    """Generate dragon curve coordinates using L-system rules."""
    axiom = "FX"
    rules = {"X": "X+YF+", "Y": "-FX-Y"}
    
    # Expand the string based on rules
    s = axiom
    for _ in range(order):
        s = "".join(rules.get(c, c) for c in s)
    
    # Convert string to coordinates
    x, y = 0, 0
    angle = 0
    coords = [(x, y)]
    stack = []
    
    for cmd in s:
        if cmd == "F":
            x += round(2 * __import__("math").cos(angle))
            y += round(2 * __import__("math").sin(angle))
            coords.append((x, y))
        elif cmd == "+":
            angle += __import__("math").pi / 2
        elif cmd == "-":
            angle -= __import__("math").pi / 2
        elif cmd == "[":
            stack.append((x, y, angle))
        elif cmd == "]":
            x, y, angle = stack.pop()
            coords.append((x, y))
    
    return coords

def render_fractal(coords, width=100, height=40):
    """Render coordinates onto a 2D text grid."""
    grid = [[" " for _ in range(width)] for _ in range(height)]
    
    # Find bounds
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    
    # Normalize and plot
    for x, y in coords:
        norm_x = int((x - min_x) / (max_x - min_x + 1) * (width - 1))
        norm_y = int((y - min_y) / (max_y - min_y + 1) * (height - 1))
        
        if 0 <= norm_x < width and 0 <= norm_y < height:
            grid[norm_y][norm_x] = "█"
    
    return "\n".join("".join(row) for row in grid)

# Main execution
print("\n" + "=" * 100)
print("DRAGON CURVE FRACTAL (Order 12)".center(100))
print("=" * 100 + "\n")

coords = dragon_curve(12)
fractal = render_fractal(coords)
print(fractal)

print("\n" + "=" * 100)
print(f"Total segments: {len(coords) - 1}".center(100))
print("=" * 100)
