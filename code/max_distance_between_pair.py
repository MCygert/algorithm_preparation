"""
LC 1855 — Maximum Distance Between a Pair of Values  [Medium]
https://leetcode.com/problems/maximum-distance-between-a-pair-of-values/
"""
from typing import List


class Solution:
    def maxDistance(self, nums1: List[int], nums2: List[int]) -> int:
        j = 0
        best_distance = 0
        for i in range(len(nums1)):
            while j < len(nums2) and nums1[i] <= nums2[j]:
                if i <= j:
                    best_distance = max(best_distance, (j - i))
                j += 1
        return best_distance

CASES = [
    # (args, expected)
    (([55, 30, 5, 4, 2], [100, 20, 10, 10, 5]), 2),
    (([2, 2, 2], [10, 10, 1]), 1),
    (([30, 29, 19, 5], [25, 25, 25, 25, 25]), 2),
    (([5], [5]), 0),
    (([10], [1]), 0),
    (([3, 3, 3], [3, 3, 3]), 2),
]


import traceback


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxDistance(*args)
        except Exception as e:
            traceback.print_exc()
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
