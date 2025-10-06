def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def binary_search(target, items):
    low, high = 0, len(items) - 1
    while high >= low:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None

def sequential_search(target, items):
    for index in range(len(items)):
        if items[index] == target:
            return index
    return None

#Givin list
numbers = [27, -3, 4, 5, 35, 2, 1, -40, 7, 18, 9, -1, 16, 100]

# Sorting the list using insertion sort
sorted_numbers = insertion_sort(numbers[:])
print("Sorted List:", sorted_numbers)

# Searching for number 9 using sequential search
target_item = 9
result_sequential = sequential_search(target_item, numbers)
if result_sequential is not None:
    print(f"Item {target_item} found at index {result_sequential}.")
else:
    print(f"Item {target_item} not found in the list.")

# Searching for number 9 using binary search (requires sorted list)
result_binary = binary_search(target_item, sorted_numbers)
if result_binary is not None:
    print(f"Item {target_item} found at index {result_binary}.")
else:
    print(f"Item {target_item} not found in the list.")

# Sequential or linear search was chosen because it works on unsorted lists and is simple to implement.
# Binary search was then used as it is more efficient on sorting lists that have already been sorted

# Real-world use case for binary search:
# Binary search is ideal for searching through large amounts of data that has been sorted already
# e.g. Dictionarys