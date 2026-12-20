# Title: Quicksort Step-by-Step Visualizer

# Visualizes the quicksort algorithm partitioning and sorting in real-time,
# showing which elements are being compared, pivoted, and moved. Fun because
# you can see the elegant divide-and-conquer strategy unfold visually.

def quicksort_visual(arr, low=0, high=None, depth=0):
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pi = partition(arr, low, high, depth)
        quicksort_visual(arr, low, pi - 1, depth + 1)
        quicksort_visual(arr, pi + 1, high, depth + 1)

def partition(arr, low, high, depth):
    pivot = arr[high]
    i = low - 1
    
    print(f"{'  ' * depth}Partitioning {arr[low:high+1]} (pivot: {pivot})")
    
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            print(f"{'  ' * depth}  Swap: {arr[low:high+1]} → {arr}")
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    print(f"{'  ' * depth}  Final: {arr[low:high+1]} → pivot at {i+1}")
    
    return i + 1

def main():
    import random
    
    test_arrays = [
        [5, 2, 8, 1, 9],
        [3, 7, 2, 9, 1, 4],
    ]
    
    for test in test_arrays:
        print(f"\n{'='*50}")
        print(f"Sorting: {test}")
        print(f"{'='*50}\n")
        
        arr = test.copy()
        quicksort_visual(arr)
        
        print(f"\n✓ Result: {arr}\n")

if __name__ == "__main__":
    main()
