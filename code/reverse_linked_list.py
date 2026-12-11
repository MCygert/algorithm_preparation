"""
LC 206 — Reverse Linked List  [Easy]
https://leetcode.com/problems/reverse-linked-list/
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        previous = None
        while node:
            tmp = node.next
            node.next = previous
            previous = node
            node = tmp
        return previous
            



CASES = [
    # (values, expected values) — runner buduje listę z tablicy i czyta wynik
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([1, 2], [2, 1]),
    ([], []),
    ([1], [1]),
]


def build_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head, limit):
    # limit chroni przed cyklem w wyniku (np. pętla 1 -> 2 -> 1)
    values = []
    while head and len(values) <= limit:
        values.append(head.val)
        head = head.next
    return values


import traceback


def run():
    s, failed = Solution(), 0
    for i, (values, expected) in enumerate(CASES, 1):
        try:
            got = to_list(s.reverseList(build_list(values)), len(values))
        except Exception as e:
            traceback.print_exc()
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  values={values!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
