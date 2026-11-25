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