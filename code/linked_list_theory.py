"""
Teoria: lista jednokierunkowa (singly linked list) — ćwiczenia mechaniczne.

Klasa ListNode wygląda tak samo jak na LeetCode. Uzupełnij trzy funkcje.
Bez list pomocniczych w ćwiczeniu 3 — przechodź po węzłach.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Ćwiczenie 1: zbuduj listę z tablicy, zwróć głowę (None dla pustej tablicy).
# [1, 2, 3] -> 1 -> 2 -> 3 -> None
def build_list(values: List[int]) -> Optional[ListNode]:
    if not values:
        return None
    head = ListNode(values[0])
    last = head
    for i in range(1, len(values)):
        last.next = ListNode(values[i])
        last = last.next
    return head
        


# Ćwiczenie 2: przejdź po liście od głowy i zwróć wartości jako tablicę.
# 1 -> 2 -> 3 -> None -> [1, 2, 3]
def to_list(head: Optional[ListNode]) -> List[int]:
    values = []
    node = head
    while node:
        values.append(node.val)
        node = node.next
    return values




# Ćwiczenie 3: wstaw nowy węzeł o wartości `val` na pozycję `index`
# (0 = nowa głowa, długość listy = na koniec). Zwróć głowę listy po zmianie.
# 1 -> 2 -> 3, val=9, index=1  ->  1 -> 9 -> 2 -> 3
def insert_at(head: Optional[ListNode], index: int, val: int) -> Optional[ListNode]:
    node = head
    if index == 0:
        return ListNode(val, head)
    for _ in range(index - 1):
        new_node = node.next
        node = new_node
    node.next = ListNode(val, node.next)
    return head



import traceback


def run():
    failed, total = 0, 0

    def check(name, fn):
        nonlocal failed, total
        total += 1
        try:
            got, expected = fn()
        except Exception as e:
            traceback.print_exc()
            print(f"{name}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            return
        if got == expected:
            print(f"{name}: OK")
        else:
            print(f"{name}: FAIL  got={got!r}  expected={expected!r}")
            failed += 1

    # ćwiczenie 1 (sprawdzane ręcznie, bez to_list)
    def ex1_basic():
        head = build_list([1, 2, 3])
        return (head.val, head.next.val, head.next.next.val, head.next.next.next), (1, 2, 3, None)
    check("ex1_test_1", ex1_basic)
    check("ex1_test_2", lambda: (build_list([]), None))
    check("ex1_test_3", lambda: ((lambda h: (h.val, h.next))(build_list([7])), (7, None)))

    # ćwiczenie 2 (lista budowana ręcznie, bez build_list)
    check("ex2_test_1", lambda: (to_list(ListNode(1, ListNode(2, ListNode(3)))), [1, 2, 3]))
    check("ex2_test_2", lambda: (to_list(None), []))
    check("ex2_test_3", lambda: (to_list(ListNode(5)), [5]))

    # ćwiczenie 3
    check("ex3_test_1", lambda: (to_list(insert_at(build_list([1, 2, 3]), 1, 9)), [1, 9, 2, 3]))
    check("ex3_test_2", lambda: (to_list(insert_at(build_list([1, 2, 3]), 0, 9)), [9, 1, 2, 3]))
    check("ex3_test_3", lambda: (to_list(insert_at(build_list([1, 2, 3]), 3, 9)), [1, 2, 3, 9]))
    check("ex3_test_4", lambda: (to_list(insert_at(None, 0, 9)), [9]))

    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
