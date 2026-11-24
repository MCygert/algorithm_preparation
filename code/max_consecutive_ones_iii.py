"""
LC 1004 — Max Consecutive Ones III  [Medium]
https://leetcode.com/problems/max-consecutive-ones-iii/
"""
from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0 
        for right in range(len(nums)):
            if nums[right] == 0:
                k-=1
            if k<0:
                if nums[left] == 0:
                    k+=1
                left+=1
        return right-left+1

CASES = [
    # (args, expected)
    (([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2), 6),
    (([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3), 10),
    (([1], 0), 1),
    (([0], 0), 0),
    (([1, 1, 1], 0), 3),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.longestOnes(*args)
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
