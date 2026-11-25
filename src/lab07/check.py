import itertools
import random
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort
 
 
def check_sorting(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"

def check_search(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        x = random.randint(-100, 100)
        original = list(nums)
        result = fn(nums, x)
        assert fn.__name__ == "binary_search" and nums != sorted(nums) or result == -1 and x not in nums or result == nums.index(x), f"{fn.__name__} ошиблась на {nums}, {x}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"

def check_two_sum(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        if len(nums) >= 2:
            nums_set = set(nums)
            unique_nums = list(nums_set)
            target = random.choice(unique_nums)
            unique_nums.remove(target)
            target += random.choice(unique_nums)
        original = list(nums)
        result = fn(nums, target)
        assert result == None and len(nums) < 2 or nums[result[0]] + nums[result[1]] == target, f"{fn.__name__} ошиблась на {nums}, {target}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"
 
if __name__ == "__main__":
    random.seed(42)
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
    for fn in (linear_search, binary_search):
        check_search(fn)
    for fn in (two_sum_brute, two_sum_fast):
        check_two_sum(fn)
    
    print("OK")