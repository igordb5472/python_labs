def bubble_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется.
 
    bubble_sort([3, 1, 2]) -> [1, 2, 3]
    bubble_sort([2, 2, 1]) -> [1, 2, 2]
    bubble_sort([]) -> []
    """

    result = nums.copy()
    for i in range(len(result)):
        done = True
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                done = False
        if done:
            break
    return result
 
 
def insertion_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется.
 
    bubble_sort([3, 1, 2]) -> [1, 2, 3]
    bubble_sort([2, 2, 1]) -> [1, 2, 2]
    bubble_sort([]) -> []"""

    result = nums.copy()
    for i in range(1, len(result)):
        for j in range(i - 1, -1, -1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
            else:
                break
    return result
 
 
def selection_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется.
 
    bubble_sort([3, 1, 2]) -> [1, 2, 3]
    bubble_sort([2, 2, 1]) -> [1, 2, 2]
    bubble_sort([]) -> []"""

    result = nums.copy()
    for i in range(len(result)):
        mn, idx = result[i], i
        for j in range(i + 1, len(result)):
            if result[j] < mn:
                mn, idx = result[j], j
        result[i], result[idx] = result[idx], result[i]
    return result