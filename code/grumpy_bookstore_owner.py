"""
LC 1052 — Grumpy Bookstore Owner  [Medium]
https://leetcode.com/problems/grumpy-bookstore-owner/
"""
from typing import List


class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        max_window = 0
        for i in range(minutes):
            if grumpy[i] == 1:
                max_window += customers[i]
        active_window = max_window
        for i in range(minutes, len(customers)):
            going_out = customers[i-minutes] if grumpy[i-minutes] == 1  else 0
            going_in = customers[i] if grumpy[i] == 1 else 0
            active_window += going_in - going_out
            max_window = max(active_window, max_window)
        total_sum = 0
        for num, grump in zip(customers, grumpy):
            if grump == 0:
                total_sum+=num
        return total_sum+max_window


CASES = [
    # (args, expected)
    (([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3), 16),
    (([1], [0], 1), 1),
    (([2, 2, 2], [1, 1, 1], 3), 6),
    (([3, 3], [0, 0], 1), 6),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxSatisfied(list(args[0]), list(args[1]), args[2])
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
