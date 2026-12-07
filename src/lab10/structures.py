from collections import deque

def stack_push(st: list, item) -> None:
    st.append(item)

def stack_pop(st: list):
    if not st: raise IndexError("pop from empty stack")
    return st.pop()

def stack_peek(st: list):
    return st[-1] if st else None

def stack_is_empty(st: list) -> bool:
    return len(st) == 0

def queue_enqueue(q: deque, item) -> None:
    q.append(item)

def queue_dequeue(q: deque):
    if not q: raise IndexError("dequeue from empty queue")
    return q.popleft()

def queue_peek(q: deque):
    return q[0] if q else None

def queue_is_empty(q: deque) -> bool:
    return len(q) == 0

def is_balanced(s: str) -> bool:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack