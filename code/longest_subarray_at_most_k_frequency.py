"""
LC 2958 — Length of Longest Subarray With at Most K Frequency  [Medium]
https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/
"""
from typing import List
from collections import defaultdict

class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        seen = defaultdict(int)
        left = 0
        longest = 0
        for i, num in enumerate(nums):
            seen[num] += 1
            while seen[num] > k:
                seen[nums[left]] -= 1
                left += 1
            longest = max(longest, i - left + 1)
        return longest


CASES = [
    # (args, expected)
    (([1, 2, 3, 1, 2, 3, 1, 2], 2), 6),
    (([1, 2, 1, 2, 1, 2, 1, 2], 1), 2),
    (([5, 5, 5, 5, 5, 5, 5], 4), 4),
    (([7], 1), 1),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxSubarrayLength(*args)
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
