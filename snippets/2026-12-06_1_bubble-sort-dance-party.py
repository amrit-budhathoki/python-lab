# Title: Bubble Sort Dance Party

# Visualizes bubble sort with colorful terminal animations showing each comparison
# and swap. The algorithm is intentionally slow so you can see every single step,
# making it fun to watch bars "bubble" into their correct positions.

import time
import random

def bubble_sort_visual(arr):
    n = len(arr)
    max_val = max(arr)
    
    for i in range(n):
        for j in range(n - i - 1):
            # Clear screen and display current state
            print("\033[2J\033[H")
            print(f"Bubble Sort Visualization (Pass {i+1}/{n})\n")
            
            # Draw bars
            for k, val in enumerate(arr):
                bar_len = int(val / max_val * 40)
                bar = "█" * bar_len
                
                # Color coding: red for comparing, green for sorted, cyan for others
                if k == j or k == j + 1:
                    color = "\033[91m"  # Red - comparing
                elif k >= n - i:
                    color = "\033[92m"  # Green - sorted
                else:
                    color = "\033[96m"  # Cyan - unsorted
                
                reset = "\033[0m"
                print(f"{color}{bar}{reset} {val:3d}")
            
            time.sleep(0.15)
            
            # Bubble swap if needed
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
                # Show swap animation
                print("\033[2J\033[H")
                print(f"Bubble Sort Visualization (Pass {i+1}/{n}) - SWAPPING!\n")
                
                for k, val in enumerate(arr):
                    bar_len = int(val / max_val * 40)
                    bar = "█" * bar_len
                    
                    if k == j or k == j + 1:
                        color = "\033[93m"  # Yellow - swapping
                    elif k >= n - i:
                        color = "\033[92m"  # Green - sorted
                    else:
                        color = "\033[96m"  # Cyan
                    
                    reset = "\033[0m"
                    print(f"{color}{bar}{reset} {val:3d}")
                
                time.sleep(0.15)
    
    # Final sorted display
    print("\033[2J\033[H")
    print("🎉 SORTED! 🎉\n")
    
    for val in arr:
        bar_len = int(val / max_val * 40)
        bar = "█" * bar_len
        print(f"\033[92m{bar}\033[0m {val:3d}")

# Run the visualization
random.seed(42)
numbers = [random.randint(10, 100) for _ in range(12)]
bubble_sort_visual(numbers)
