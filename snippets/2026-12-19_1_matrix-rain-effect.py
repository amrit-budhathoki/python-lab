# Title: Matrix Rain Effect

# Classic "digital rain" animation inspired by The Matrix. Watch green characters cascade down the terminal in an endless waterfall, with random streaks and fading trails that create a mesmerizing effect. It's a visual feast that demonstrates terminal control and randomization in just a few lines.

import random
import time
import sys

WIDTH = 80
HEIGHT = 24
columns = [0] * WIDTH

print('\033[2J\033[H', end='')
print('\033[?25l', end='')

try:
    for _ in range(200):
        sys.stdout.write('\033[H')
        
        for col in range(WIDTH):
            if random.random() < 0.3:
                columns[col] = random.randint(5, HEIGHT)
        
        for row in range(HEIGHT):
            line = ''
            for col in range(WIDTH):
                if columns[col] > 0:
                    if columns[col] == row:
                        line += '\033[92m' + chr(random.randint(33, 126)) + '\033[0m'
                    elif row > columns[col] and columns[col] + 5 > row:
                        line += '\033[92;2m' + chr(random.randint(33, 126)) + '\033[0m'
                    else:
                        line += ' '
                else:
                    line += ' '
                columns[col] -= 1
            
            print(line)
        
        time.sleep(0.05)
        sys.stdout.flush()

finally:
    print('\033[?25h', end='')
    print('\033[2J\033[H', end='')
