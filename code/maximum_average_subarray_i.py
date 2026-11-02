"""
LC 643 — Maximum Average Subarray I  [Easy]
https://leetcode.com/problems/maximum-average-subarray-i/
"""
from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        highest_total = sum([x for x in nums[:k]])
        previous_total = highest_total
        for i in range(k, len(nums)):
            previous_total += nums[i] - nums[i - k]
            highest_total = max(previous_total, highest_total)
        return highest_total/k


# Wynik to float — porównujemy z tolerancją 1e-5 (tak jak LeetCode).
CASES = [
    # (args, expected)
    (([1, 12, -5, -6, 50, 3], 4), 12.75),
    (([5], 1), 5.0),
    (([3, 3, 3, 3], 2), 3.0),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.findMaxAverage(list(args[0]), args[1])
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got is not None and abs(got - expected) < 1e-5:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
