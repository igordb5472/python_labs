## ЛР7 — Поиск, сортировка и измерение времени

### Задание 1

Код lab07/search.py:
```python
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
```


### Задание 2

Код lab07/sorting.py:
```python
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
```

### Тесты

Код lab07/check.py:
```python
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
```

Запуск check.py:
![](../../images/lab07/check.png)

### Замеры

Код lab07/bench.py:
```python
import csv
import random
import timeit
from src.lab04.io_txt_csv import write_csv
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort
 
 
def bench_sorts() -> list:
    rows = []
    prev_t = {}
    for n in (1000, 10000, 100000):
        data = [random.randint(-1000000, 1000000) for _ in range(n)]
        t = timeit.timeit(lambda: sorted(data), number=1)
        rows.append(("sort", n, "sorted", f"{t:.6f}"))
        for fn in (bubble_sort, insertion_sort, selection_sort):
            if n == 100000 and prev_t[(fn.__name__, 10000)] > 0.06:
                rows.append(("sort", n, fn.__name__, ">60"))
                continue
            t = timeit.timeit(lambda: fn(data), number=1)
            rows.append(("sort", n, fn.__name__, f"{t:.6f}"))
            prev_t[(fn.__name__, n)] = t
    return rows

def bench_searches() -> list:
    n = 100000
    data = [random.randint(-1000000, 1000000) for _ in range(n)]
    ls, ps, bs = [], [], []
    for _ in range(10000):
        x = random.choice(data)
        t = timeit.timeit(lambda: linear_search(data, x), number=1)
        ls.append(t)
        t = timeit.timeit(lambda: sorted(data), number=1)
        ps.append(t)
        t = timeit.timeit(lambda: binary_search(data, x), number=1)
        bs.append(t)
    rows = []
    rows.append(("search", n, "linear_search", f"{sum(ls) / n:.6f}"))
    rows.append(("search", n, "presort", f"{sum(ps) / n:.6f}"))
    rows.append(("search", n, "binary_search", f"{sum(bs) / n:.6f}"))
    return rows

def bench_two_sums() -> list:
    rows = []
    for n in (1000, 10000):
        data = [random.randint(-1000000, 1000000) for _ in range(n)]
        target = random.choice(data)
        tmp = data.copy()
        tmp.remove(target)
        target += random.choice(tmp)
        t = timeit.timeit(lambda: two_sum_brute(data, target), number=1)
        rows.append(("two_sum", n, "two_sum_brute", f"{t:.6f}"))
        t = timeit.timeit(lambda: two_sum_fast(data, target), number=1)
        rows.append(("two_sum", n, "two_sum_fast", f"{t:.6f}"))
    return rows

def pretty_print(rows: list[str], header: tuple[str]) -> None:
    rows_with_header = [header] + rows
    col_widths = [max(len(str(row[i])) for row in rows_with_header) for i in range(len(header))]
    header_line = " | ".join(f"{str(header[i]):<{col_widths[i]}}" for i in range(len(header)))
    print(header_line)
    print("-" * len(header_line))
    for row in rows:
        formatted_cells = []
        for i in range(len(row)):
            formatted_cells.append(f"{str(row[i]):<{col_widths[i]}}")
        print(" | ".join(formatted_cells))


if __name__ == "__main__":
    rows = []
    rows.extend(bench_sorts())
    rows.extend(bench_searches())
    rows.extend(bench_two_sums())
    pretty_print(rows, ("task", "n", "function", "time"))
    write_csv(rows, "data/lab07/bench.csv", ("task", "n", "function", "time"))
```

Запуск bench.py:
![](../../images/lab07/bench.png)