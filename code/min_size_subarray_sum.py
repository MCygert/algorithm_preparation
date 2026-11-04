"""
LC 209 — Minimum Size Subarray Sum  [Medium]
https://leetcode.com/problems/minimum-size-subarray-sum/
"""
from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total_sum = 0
        window_length = len(nums) + 1
        for i, num in enumerate(nums):
            total_sum += num
            while total_sum >= target:
                window_length = min(window_length, i - left + 1)
                total_sum -= nums[left]
                left += 1
        return window_length if window_length != len(nums) + 1 else 0



                



CASES = [
    # (args, expected)
    ((7, [7, 1, 1, 1, 1, 4, 3]), 1),
    ((7, [2, 3, 1, 2, 4, 3]), 2),
    ((4, [1, 4, 4]), 1),
    ((11, [1, 1, 1, 1, 1, 1, 1, 1]), 0),
    ((5, [5]), 1),
    ((6, [5]), 0),
    ((4, [2, 2, 2]), 2),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.minSubArrayLen(args[0], list(args[1]))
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
