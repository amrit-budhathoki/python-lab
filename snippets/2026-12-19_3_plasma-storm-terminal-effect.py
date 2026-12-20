# Title: Plasma Storm Terminal Effect

# Creates an animated plasma effect that swirls and pulses across the terminal.
# Uses sine and cosine waves with time-based animation to generate a mesmerizing
# colored pattern that changes smoothly, demonstrating mathematical beauty in real-time.

import time
import math
import os

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def get_color(value):
    colors = [
        '\033[38;5;16m',   # black
        '\033[38;5;17m',   # dark blue
        '\033[38;5;18m',   # darker blue
        '\033[38;5;19m',   # blue
        '\033[38;5;20m',   # darker cyan
        '\033[38;5;21m',   # cyan
        '\033[38;5;27m',   # light cyan
        '\033[38;5;33m',   # light blue
        '\033[38;5;39m',   # lighter blue
        '\033[38;5;45m',   # bright cyan
        '\033[38;5;51m',   # very bright cyan
        '\033[38;5;87m',   # white cyan
    ]
    return colors[int(value) % len(colors)]

def generate_plasma(width, height, time_val):
    frame = []
    for y in range(height):
        row = []
        for x in range(width):
            # Combine multiple sine/cosine waves for complex patterns
            value = (
                math.sin(x * 0.1 + time_val) +
                math.sin(y * 0.1 + time_val * 0.7) +
                math.sin((x + y) * 0.05 + time_val * 1.3) +
                math.cos(math.sqrt(x*x + y*y) * 0.1 + time_val * 0.5)
            )
            # Normalize to 0-11 range for color selection
            color_idx = int((value + 4) * 1.5) % 12
            color = get_color(color_idx)
            row.append(f"{color}█")
        frame.append(''.join(row))
    return '\n'.join(frame)

def main():
    width = 80
    height = 24
    duration = 5
    
    start_time = time.time()
    frame_count = 0
    
    while time.time() - start_time < duration:
        clear_screen()
        elapsed = time.time() - start_time
        plasma = generate_plasma(width, height, elapsed)
        print(plasma)
        print(f"\033[0m Frame: {frame_count}")
        time.sleep(0.05)
        frame_count += 1
    
    clear_screen()
    print("\033[0m Plasma storm complete!")

if __name__ == "__main__":
    main()
