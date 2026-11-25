def linear_search(nums, x):
    """Индекс первого вхождения x или -1.
 
    linear_search([4, 2, 7, 2], 2) -> 1
    linear_search([4, 2, 7, 2], 9) -> -1
    linear_search([], 1) -> -1
    """

    for i in range(len(nums)):
        if nums[i] == x:
            return i

    return -1
 
 
def binary_search(sorted_nums, x):
    """Индекс x в отсортированном по возрастанию списке или -1.
    На неотсортированном списке результат не определён.
 
    binary_search([1, 3, 5, 7], 5) -> 2
    binary_search([1, 3, 5, 7], 4) -> -1
    binary_search([5], 5) -> 0
    binary_search([], 5) -> -1
    """

    if len(sorted_nums) == 0:
        return -1
    l, r = -1, len(sorted_nums) - 1
    while r - l > 1:
        m = (l + r) // 2
        if sorted_nums[m] >= x:
            r = m
        else:
            l = m
    if sorted_nums[r] == x:
        return r
    return -1
    
 
 
def two_sum_brute(nums, target):
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None.
 
    two_sum_brute([2, 7, 11, 15], 9) -> (0, 1)
    two_sum_brute([1, 2], 10) -> None
    """

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None
 
 
def two_sum_fast(nums, target):
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None.
 
    two_sum_brute([2, 7, 11, 15], 9) -> (0, 1)
    two_sum_brute([1, 2], 10) -> None
    """

    used = {}
    for i in range(len(nums)):
        if target - nums[i] in used:
            return (used[target - nums[i]], i)
        used[nums[i]] = i
    return None