"""
LC 977 — Squares of a Sorted Array  [Easy]
https://leetcode.com/problems/squares-of-a-sorted-array/
"""
from typing import List


class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        for i in range(len(nums)):
            nums[i] = nums[i] ** 2
        nums.sort()
        return nums 



CASES = [
    # (args, expected)
    (([-4, -1, 0, 3, 10],), [0, 1, 9, 16, 100]),
    (([-7, -3, 2, 3, 11],), [4, 9, 9, 49, 121]),
    (([5],), [25]),
    (([2, 2, 2],), [4, 4, 4]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.sortedSquares(list(args[0]))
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
