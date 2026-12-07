class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_from_list(values: list):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head

def ll_to_list(head):
    result = []
    cur = head
    while cur:
        result.append(cur.value)
        cur = cur.next
    return result

def ll_length(head) -> int:
    cnt = 0
    cur = head
    while cur:
        cnt += 1
        cur = cur.next
    return cnt

def ll_prepend(head, value):
    return Node(value, head)

def ll_append(head, value):
    new_node = Node(value)
    if head is None: return new_node
    cur = head
    while cur.next:
        cur = cur.next
    cur.next = new_node
    return head

def ll_insert(head, idx, value):
    if idx < 0 or idx > ll_length(head): raise IndexError("index out of range")
    if idx == 0: return ll_prepend(head, value)
    cur = head
    for _ in range(idx - 1):
        cur = cur.next
    cur.next = Node(value, cur.next)
    return head

def ll_remove(head, value):
    if head is None: raise ValueError(f"{value!r} not in list")
    if head.value == value: return head.next
    cur = head
    while cur.next and cur.next.value != value:
        cur = cur.next
    if cur.next is None: raise ValueError(f"{value!r} not in list")
    cur.next = cur.next.next
    return head

def ll_reverse(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def ll_repr(head):
    if head is None: return "None"
    parts = []
    cur = head
    while cur:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    return " -> ".join(parts) + " -> None"