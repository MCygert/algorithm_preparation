"""
LC 713 — Subarray Product Less Than K  [Medium]
https://leetcode.com/problems/subarray-product-less-than-k/
"""
from typing import List


class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        left = 0
        result = 0
        product = 1
        for i, right in enumerate(nums):
            product *= right
            while product >= k and left <= i:
                product //= nums[left]
                left += 1
            result += (i - left)  + 1
        return result




CASES = [
    # (args, expected)
    (([1,1,1], 1), 0),
    (([10, 5, 2, 6], 100), 8),
    (([1, 2, 3], 0), 0),
    (([1], 2), 1),
    (([5], 5), 0),
    (([2, 2, 2], 100), 6),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.numSubarrayProductLessThanK(*args)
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
