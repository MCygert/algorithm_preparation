"""
LC 2 — Add Two Numbers  [Medium]
https://leetcode.com/problems/add-two-numbers/
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        node_l1 = l1
        node_l2 = l2
        head = ListNode()
        output = head
        remainder = 0
        while node_l1 is not None or node_l2 is not None or remainder != 0:
            val_node_l1 = 0 if node_l1 is None else node_l1.val
            val_node_l2 = 0 if node_l2 is None else node_l2.val

            total = val_node_l1 + val_node_l2 + remainder
            if remainder == 1:
                remainder = 0
            remainder = total // 10
            output.next = ListNode(total % 10)
            output = output.next
            if node_l1 is not None:
                node_l1 = node_l1.next
            if node_l2 is not None:
                node_l2 = node_l2.next
        return head.next




       
CASES = [
    # (l1 values, l2 values, expected values) — runner builds the lists and reads the result
    ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
    ([0], [0], [0]),
    ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),
    ([1], [2], [3]),
]


def build_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head, limit):
    values = []
    while head and len(values) <= limit:
        values.append(head.val)
        head = head.next
    return values


import traceback


def run():
    s, failed = Solution(), 0
    for i, (a, b, expected) in enumerate(CASES, 1):
        try:
            got = to_list(s.addTwoNumbers(build_list(a), build_list(b)), len(a) + len(b) + 1)
        except Exception as e:
            traceback.print_exc()
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  l1={a!r}  l2={b!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
