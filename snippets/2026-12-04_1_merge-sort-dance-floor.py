# Title: Merge Sort Dance Floor

# Visualizes merge sort in real-time by displaying the array state as it recursively
# splits and merges. Each step is shown with ASCII bars, creating a mesmerizing dance
# of numbers finding their sorted order. It's interesting because you see how divide-and-conquer
# elegantly reorganizes chaos into order through recursive symmetry.

import random
import time

def visualize_bar(val, max_val, width=30):
    filled = int(width * val / max_val)
    return '█' * filled + '░' * (width - filled)

def merge_sort_visual(arr, depth=0, pos=""):
    if len(arr) <= 1:
        return arr
    
    print(f"\n{'  ' * depth}Split {pos}: {arr}")
    for val in arr:
        print(f"{'  ' * depth}  {visualize_bar(val, max(arr) if arr else 1)}")
    time.sleep(0.3)
    
    mid = len(arr) // 2
    left = merge_sort_visual(arr[:mid], depth + 1, "LEFT")
    right = merge_sort_visual(arr[mid:], depth + 1, "RIGHT")
    
    merged = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    print(f"\n{'  ' * depth}Merge {pos}: {merged}")
    for val in merged:
        print(f"{'  ' * depth}  {visualize_bar(val, 100)}")
    time.sleep(0.3)
    
    return merged

def main():
    print("🎵 MERGE SORT DANCE FLOOR 🎵")
    print("=" * 50)
    
    arr = [random.randint(10, 100) for _ in range(8)]
    print(f"\nOriginal array: {arr}\n")
    
    result = merge_sort_visual(arr)
    
    print("\n" + "=" * 50)
    print(f"✨ SORTED! ✨")
    print(f"Final: {result}")
    print("=" * 50)

if __name__ == "__main__":
    main()
