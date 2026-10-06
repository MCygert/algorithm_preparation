"""
LC 11 — Container With Most Water  [Medium]
https://leetcode.com/problems/container-with-most-water/
"""
from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        diff = 0
        if len(height) < 2:
            return 0
        while left < right:
            temp_diff = min(height[left], height[right]) * (right - left)
            if temp_diff > diff:
                diff = temp_diff
            if height[left] > height[right]:
                right-=1
            else:
                left+=1
        return diff 
            
            


CASES = [
    # (args, expected)
    (([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
    (([1, 1],), 1),
    (([],), 0),
    (([5],), 0),
    (([4, 4, 4, 4],), 12),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxArea(*args)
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
