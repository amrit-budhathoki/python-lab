# Title: Sierpinski Carpet Zoom
# Renders an ASCII Sierpinski carpet fractal with a zoom animation that dives
# into the infinite self-similar structure, creating a hypnotic tunnel effect.

def sierpinski_value(x, y, depth):
    """Check if point is in Sierpinski carpet using recursive subdivision."""
    if depth == 0:
        return True
    size = 3 ** depth
    third = size // 3
    
    # Middle square is always empty
    if third <= x < 2 * third and third <= y < 2 * third:
        return False
    
    # Recursively check in smaller regions
    return sierpinski_value(x % third, y % third, depth - 1)

def render_carpet(zoom_level, size=40):
    """Render Sierpinski carpet at given zoom level."""
    scale = 3 ** zoom_level
    lines = []
    for y in range(size):
        row = ""
        for x in range(size):
            # Map screen coordinates to fractal space
            fx = (x * scale) // size
            fy = (y * scale) // size
            
            # Use higher depth for more detail at zoom
            if sierpinski_value(fx, fy, zoom_level + 4):
                row += "█"
            else:
                row += " "
        lines.append(row)
    return lines

def main():
    import time
    
    print("\n" + "=" * 42)
    print("  SIERPINSKI CARPET FRACTAL ZOOM")
    print("=" * 42 + "\n")
    
    # Animate zoom levels
    for zoom in range(6):
        # Clear screen effect
        print("\033[2J\033[H")
        
        lines = render_carpet(zoom, size=40)
        
        # Print with border
        print("┌" + "─" * 40 + "┐")
        for line in lines:
            print("│" + line + "│")
        print("└" + "─" * 40 + "┘")
        
        print(f"\nZoom Level: {zoom} | Depth: {zoom + 4}")
        print("Diving into infinite self-similarity...\n")
        
        time.sleep(0.8)
    
    print("=" * 42)
    print("  Fractal dive complete!")
    print("=" * 42)

if __name__ == "__main__":
    main()
