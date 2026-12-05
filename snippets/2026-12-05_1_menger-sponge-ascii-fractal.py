# Title: Menger Sponge ASCII Fractal
# Renders a 3D Menger Sponge projection in ASCII by recursively subdividing a cube
# and removing the center, creating a beautiful self-similar fractal pattern

def menger_sponge(size, depth):
    """Generate Menger Sponge at given depth"""
    if depth == 0:
        return [[True] * size for _ in range(size)]
    
    prev = menger_sponge(size // 3, depth - 1)
    result = [[True] * size for _ in range(size)]
    
    third = size // 3
    for i in range(size):
        for j in range(size):
            # Map to which third we're in
            third_i = i // third
            third_j = j // third
            
            # Center is always empty
            if third_i == 1 and third_j == 1:
                result[i][j] = False
            else:
                # Recursively check the smaller pattern
                local_i = i % third
                local_j = j % third
                result[i][j] = prev[local_i][local_j]
    
    return result

def render_sponge(grid, width=40):
    """Render grid with 3D projection effect"""
    height = len(grid)
    output = []
    
    for i in range(height):
        row = ""
        for j in range(len(grid[i])):
            if grid[i][j]:
                # Create 3D effect with offset based on position
                offset = (i + j) % 2
                if offset:
                    row += "█ "
                else:
                    row += "▓ "
            else:
                row += "  "
        output.append(row)
    
    return "\n".join(output)

def animate_sponge():
    """Display Menger Sponge at increasing depths"""
    print("\n" + "="*50)
    print("MENGER SPONGE - Fractal Dimension")
    print("="*50 + "\n")
    
    for depth in range(1, 4):
        size = 3 ** depth
        print(f"Depth {depth} (Size {size}x{size}):\n")
        
        grid = menger_sponge(size, depth)
        rendered = render_sponge(grid)
        print(rendered)
        print(f"\nFractal dimension ≈ {2.727:.3f}")
        print("-" * 50 + "\n")

animate_sponge()
