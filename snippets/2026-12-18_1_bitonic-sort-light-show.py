# Title: Bitonic Sort Light Show

# Visualizes bitonic sort, a parallel-friendly algorithm that recursively divides
# the array into bitonic sequences and merges them. Watch as colors shift through
# the terminal as comparisons and swaps happen, creating a mesmerizing pattern.

import time
import os

def bitonic_sort(arr, low, cnt, direction):
    if cnt > 1:
        k = cnt // 2
        bitonic_sort(arr, low, k, 1)
        bitonic_sort(arr, low + k, cnt - k, 0)
        bitonic_merge(arr, low, cnt, direction)

def bitonic_merge(arr, low, cnt, direction):
    if cnt > 1:
        k = cnt // 2
        for i in range(low, low + k):
            if (direction == (arr[i] > arr[i + k])):
                arr[i], arr[i + k] = arr[i + k], arr[i]
                visualize(arr, [i, i + k])
        bitonic_merge(arr, low, k, direction)
        bitonic_merge(arr, low + k, cnt - k, direction)

def visualize(arr, highlighted=None):
    os.system('clear' if os.name == 'posix' else 'cls')
    max_val = max(arr) if arr else 1
    colors = ['\033[91m', '\033[92m', '\033[93m', '\033[94m', '\033[95m', '\033[96m']
    reset = '\033[0m'
    
    for idx, val in enumerate(arr):
        color = colors[(val // max(1, max_val // 6)) % len(colors)]
        char = '█' * (val // max(1, max_val // 20) + 1)
        if highlighted and idx in highlighted:
            print(f'\033[1m{color}{char}{reset}', end=' ')
        else:
            print(f'{color}{char}{reset}', end=' ')
    
    print(f"\n{' '.join(map(str, arr[:20]))}")
    time.sleep(0.02)

import random
arr = [random.randint(1, 100) for _ in range(16)]
print("Starting Bitonic Sort Visualization...\n")
visualize(arr)
time.sleep(0.5)
bitonic_sort(arr, 0, len(arr), 1)
print("\n✨ Sort complete! ✨")
