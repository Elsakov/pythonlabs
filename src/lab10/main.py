from collections import deque
from src.lab10.structures import *
from src.lab10.linked_list import *
from src.lab10.bench import run_benchmarks

def run_demos():
    print("=" * 50)
    print("A. ДЕМОНСТРАЦИЯ СТЕКА И ОЧЕРЕДИ")
    print("=" * 50)
    
    st = []
    stack_push(st, 10)
    stack_push(st, 20)
    stack_push(st, 30)
    print('Стек после добавления:', st)
    print('Верхний элемент (peek):', stack_peek(st))
    print('Сняли элемент (pop):', stack_pop(st))
    print('Стек теперь:', st)

    print("-" * 50)
    q = deque()
    queue_enqueue(q, 'A')
    queue_enqueue(q, 'B')
    queue_enqueue(q, 'C')
    print('Очередь после добавления:', list(q))
    print('Взяли элемент (dequeue):', queue_dequeue(q))
    print('Очередь теперь:', list(q))

    print("-" * 50)
    print('Проверка скобок "([{}])":', is_balanced('([{}])'))
    print('Проверка скобок "([)]":', is_balanced('([)]'))

    print("\n" + "=" * 50)
    print("B. ДЕМОНСТРАЦИЯ СВЯЗНОГО СПИСКА")
    print("=" * 50)
    
    head = ll_from_list([1, 2, 3])
    print('Исходный список:', ll_repr(head))
    head = ll_prepend(head, 0)
    print('Добавили в начало:', ll_repr(head))
    head = ll_append(head, 4)
    print('Добавили в конец:', ll_repr(head))
    head = ll_reverse(head)
    print('Развернули:', ll_repr(head))
    print('Длина списка:', ll_length(head))
    print('В виде обычного list:', ll_to_list(head))

def run_bench_table():
    print("\n" + "=" * 50)
    print("C. БЕНЧМАРКИ")
    print("=" * 50)
    
    rows = run_benchmarks()
    
    print(f"{'операция':<30} {'n':>8} {'list':>12} {'deque/ll':>12} {'во сколько раз':>15}")
    print("-" * 85)
    for row in rows[1:]:
        print(f"{row[0]:<30} {row[1]:>8} {row[2]:>12} {row[3]:>12} {row[4]:>15}")
    print("\nРезультаты сохранены в data/lab10/bench.csv")

if __name__ == "__main__":
    run_demos()
    run_bench_table()