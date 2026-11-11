"""
LC 1695 — Maximum Erasure Value  [Medium]
https://leetcode.com/problems/maximum-erasure-value/
"""
from typing import List


class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        best = 0
        left = 0
        seen = {}
        actual = 0
        for i, num in enumerate(nums):
            if num in seen and seen[num] >= left:
                for j in range(left, seen[num]+1):
                    actual -= nums[j]
                left = seen[num] + 1
            seen[num] = i
            actual += num
            best = max(best, actual)
        return best
            




CASES = [
    # (args, expected)
    (([1, 2, 3, 2, 1, 3, 10],), 16),
    (([4, 2, 4, 5, 6],), 17),
    (([5, 2, 1, 2, 5, 2, 1, 2, 5],), 8),
    (([7],), 7),
    (([3, 3, 3],), 3),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maximumUniqueSubarray(list(args[0]))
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
