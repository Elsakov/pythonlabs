import timeit
import csv
import os
from collections import deque
from src.lab10.linked_list import ll_from_list, ll_prepend

def run_benchmarks():
    sizes = [10000, 100000]
    rows = [["операция", "n", "list", "deque/ll", "во сколько раз"]]

    for n in sizes:
        # 1. Очередь
        lst = list(range(n))
        dq = deque(range(n))
        t_list = timeit.timeit(lambda: lst.pop(0), number=n)
        t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
        rows.append(["queue pop(0) vs popleft()", n, f"{t_list:.6f}", f"{t_deque:.6f}", f"{t_list/t_deque:.2f}"])

        # 2. Вставка в начало
        lst2 = []
        def run_list_insert():
            for i in range(n): lst2.insert(0, i)
        
        head = ll_from_list(list(range(n)))
        def run_ll_prepend():
            nonlocal head
            for i in range(n): head = ll_prepend(head, i)

        t_ins = timeit.timeit(run_list_insert, number=1)
        t_ll = timeit.timeit(run_ll_prepend, number=1)
        rows.append(["insert(0) vs ll_prepend", n, f"{t_ins:.6f}", f"{t_ll:.6f}", f"{t_ins/t_ll:.2f}"])

    os.makedirs("data/lab10", exist_ok=True)
    with open("data/lab10/bench.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    return rows