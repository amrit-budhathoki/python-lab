# Title: Insertion Sort Neon Glow

# Visualizes insertion sort by drawing a neon-style bar chart that updates in real-time
# as elements are inserted into their correct positions. Fun because it shows the algorithm
# "building up" a sorted section from left to right with colorful ASCII bars.

import time
import random

def visualize_insertion_sort(arr, speed=0.05):
    n = len(arr)
    colors = ['\033[91m', '\033[92m', '\033[93m', '\033[94m', '\033[95m', '\033[96m']
    reset = '\033[0m'
    
    def draw_bar(val, max_val, is_sorted=False, is_current=False):
        bar_len = int((val / max_val) * 30)
        color = colors[3] if is_current else (colors[1] if is_sorted else colors[0])
        glow = '█' * bar_len
        return f"{color}{glow}{reset}"
    
    def display(sorted_up_to=-1, current_idx=-1):
        print('\033[2J\033[H', end='')
        print("╔════════════════════════════════════╗")
        print("║   INSERTION SORT NEON VISUALIZER   ║")
        print("╚════════════════════════════════════╝\n")
        
        for i, val in enumerate(arr):
            is_sorted = i <= sorted_up_to
            is_current = i == current_idx
            bar = draw_bar(val, max(arr), is_sorted, is_current)
            status = "✓" if is_sorted else "→" if is_current else " "
            print(f"{status} [{i:2d}] {bar} {val:3d}")
        
        print(f"\nSorted: {sorted_up_to + 1}/{n}")
    
    display()
    time.sleep(1)
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            display(j - 1, j)
            time.sleep(speed)
            j -= 1
        
        arr[j + 1] = key
        display(i, i)
        time.sleep(speed)
    
    display(n - 1, -1)
    print("\n" + "✨ SORT COMPLETE ✨".center(40))
    time.sleep(1)

random.seed(42)
data = [random.randint(10, 99) for _ in range(12)]
visualize_insertion_sort(data, speed=0.08)
