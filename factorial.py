def linear_search(arr, target):
    """
    Searches for a target value in an array using the Linear Search algorithm.

    Args:
        arr (list): The list of elements to search through.
        target: The value to find.

    Returns:
        int: The index of the target if found, otherwise -1.
    """

    # 1. Start from the leftmost element and one by one compare x with each element. (Looping)
    for i in range(len(arr)):
        # 2. If x matches with an element, return the index. (Branching)
        if arr[i] == target:
            return i  # Found the target, immediately return the index (position)

    # 3. If x doesn’t match with any of elements, return -1.
    # This line is reached only if the loop finishes without finding the target.
    return -1

# --- Example Usage ---

# Example 1: Target is found
data = [10, 5, 20, 8, 15]
value_to_find = 8
index = linear_search(data, value_to_find)

if index != -1:
    print(f"The value {value_to_find} was found at index: {index}") # Output: The value 8 was found at index: 3
else:
    print(f"The value {value_to_find} was not found in the array.")

# Example 2: Target is NOT found
data_2 = [1, 2, 3, 4, 5]
value_to_find_2 = 99
index_2 = linear_search(data_2, value_to_find_2)

if index_2 != -1:
    print(f"The value {value_to_find_2} was found at index: {index_2}")
else:
    print(f"The value {value_to_find_2} was not found in the array.") # Output: The value 99 was not found in the array.