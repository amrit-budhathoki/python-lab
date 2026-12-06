# Title: Cocktail Sort Visualizer
# A bidirectional bubble sort that bounces back and forth through the array,
# creating a mesmerizing animation as elements gradually settle into place.

import time
import random

def cocktail_sort_visual(arr):
    n = len(arr)
    start = 0
    end = n - 1
    swapped = True
    
    while swapped and start < end:
        swapped = False
        
        # Forward pass
        for i in range(start, end):
            print(f"\033[2J\033[H")
            print("Forward pass →")
            visualize(arr, i, i + 1)
            time.sleep(0.05)
            
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        
        end -= 1
        
        if not swapped:
            break
        
        swapped = False
        
        # Backward pass
        for i in range(end, start, -1):
            print(f"\033[2J\033[H")
            print("Backward pass ←")
            visualize(arr, i - 1, i)
            time.sleep(0.05)
            
            if arr[i - 1] > arr[i]:
                arr[i - 1], arr[i] = arr[i], arr[i - 1]
                swapped = True
        
        start += 1
    
    print(f"\033[2J\033[H")
    print("Sorted! ✨")
    visualize(arr, -1, -1)

def visualize(arr, idx1, idx2):
    max_val = max(arr)
    for i, val in enumerate(arr):
        bar_len = int(val / max_val * 30)
        bar = "█" * bar_len
        
        if i == idx1 or i == idx2:
            color = "\033[92m"
        else:
            color = "\033[94m"
        
        print(f"{color}{val:3d} {bar}\033[0m")

if __name__ == "__main__":
    arr = [random.randint(10, 99) for _ in range(12)]
    cocktail_sort_visual(arr)
