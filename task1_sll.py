from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable, Tuple

@dataclass
class Node:
    val: int
    next: Optional["Node"] = None

def from_iter(it: Iterable[int]) -> Optional[Node]:
    head = tail = None
    for x in it:
        n = Node(x)
        if head is None:
            head = tail = n
        else:
            tail.next = n
            tail = n
    return head

def to_list(head: Optional[Node]) -> list[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

# 1) Реверсування (in-place)
def reverse(head: Optional[Node]) -> Optional[Node]:
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

# 2) Злиття ДВОХ відсортованих списків
def merge_sorted(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    dummy = Node(0); tail = dummy
    while a and b:
        if a.val <= b.val:
            tail.next = a; a = a.next
        else:
            tail.next = b; b = b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next

# 3) Сортування злиттям для SLL
def split_mid(head: Node) -> Tuple[Node, Node]:
    slow = head; fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None
    return head, mid

def merge_sort(head: Optional[Node]) -> Optional[Node]:
    if head is None or head.next is None:
        return head
    left, right = split_mid(head)
    left = merge_sort(left)
    right = merge_sort(right)
    return merge_sorted(left, right)

if __name__ == "__main__":
    a = from_iter([7,3,9,1,4,8])
    print("orig  :", to_list(a))
    r = reverse(a)
    print("reversed:", to_list(r))
    s = merge_sort(r)
    print("sorted:", to_list(s))
    b = from_iter([0,2,5,10])
    print("merge :", to_list(merge_sorted(s,b)))