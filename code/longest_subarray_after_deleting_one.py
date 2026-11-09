"""
LC 1493 — Longest Subarray of 1's After Deleting One Element  [Medium]
https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/
"""
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        left = 0
        last_zero = -1
        longest_subarray = 0
        for i, num in enumerate(nums):
            if num == 0:
                left = last_zero + 1
                last_zero = i
            longest_subarray = max(longest_subarray, (i - left ) )
        return longest_subarray



CASES = [
    # (args, expected)
    (([1, 1, 0, 1],), 3),
    (([0, 1, 1, 1, 0, 1, 1, 0, 1],), 5),
    (([1, 1, 1],), 2),
    (([1],), 0),
    (([0],), 0),
    (([0, 0, 0],), 0),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.longestSubarray(list(args[0]))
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
