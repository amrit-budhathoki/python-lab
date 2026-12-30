# Title: Droste Zoom Portal

# Creates a recursive tunnel effect that zooms infinitely inward through ASCII characters,
# simulating the Droste effect (a picture containing itself). Hypnotic and mathematically elegant!

import time
import math

def droste_frame(frame_num, width=80, height=24):
    """Generate a single frame of the Droste zoom effect"""
    output = []
    center_x, center_y = width / 2, height / 2
    zoom = 1 + frame_num * 0.15
    rotation = frame_num * 0.1
    
    chars = "░▒▓█▓▒░ "
    
    for y in range(height):
        line = ""
        for x in range(width):
            # Translate to center
            dx = (x - center_x) / zoom
            dy = (y - center_y) / zoom
            
            # Apply rotation
            rot_x = dx * math.cos(rotation) - dy * math.sin(rotation)
            rot_y = dx * math.sin(rotation) + dy * math.cos(rotation)
            
            # Calculate distance and angle
            dist = math.sqrt(rot_x**2 + rot_y**2)
            angle = math.atan2(rot_y, rot_x)
            
            # Create the fractal pattern
            pattern = (math.sin(dist * 0.5 + frame_num * 0.3) + 
                      math.sin(angle * 3 + frame_num * 0.2) + 2)
            
            char_idx = int((pattern / 4) * len(chars)) % len(chars)
            line += chars[char_idx]
        
        output.append(line)
    
    return "\n".join(output)

def main():
    """Animate the Droste effect"""
    print("\033[?25l", end="", flush=True)  # Hide cursor
    
    try:
        for frame in range(50):
            print("\033[H", end="", flush=True)  # Move cursor to home
            print(droste_frame(frame))
            time.sleep(0.05)
        
        # Final zoom burst
        for frame in range(50, 60):
            print("\033[H", end="", flush=True)
            print(droste_frame(frame))
            time.sleep(0.03)
    
    finally:
        print("\033[?25h", end="", flush=True)  # Show cursor
        print("\n✨ Droste portal closed")

if __name__ == "__main__":
    main()
