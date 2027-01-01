# Title: Merge Sort Step-by-Step Visualizer
# Shows how merge sort divides and conquers an array through each phase.
# Interesting because it visualizes the elegant recursive divide-and-conquer strategy
# that makes merge sort optimal, with clear before/after snapshots at each merge operation.

def merge_sort_visual(arr, depth=0):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    print(f"{'  ' * depth}Split: {arr} → {left} + {right}")
    
    left = merge_sort_visual(left, depth + 1)
    right = merge_sort_visual(right, depth + 1)
    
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
    
    print(f"{'  ' * depth}Merge: {left} + {right} = {merged}")
    
    return merged

print("=" * 60)
print("MERGE SORT STEP-BY-STEP VISUALIZATION")
print("=" * 60)
print()

test_array = [38, 27, 43, 3, 9, 82, 10]
print(f"Original array: {test_array}")
print()
print("Splitting phase (top-down division):")
print()

result = merge_sort_visual(test_array)

print()
print("=" * 60)
print(f"Final sorted array: {result}")
print("=" * 60)
