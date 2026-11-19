"""
LC 16 — 3Sum Closest  [Medium]
https://leetcode.com/problems/3sum-closest/
"""
from typing import List


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        best = sum(nums[:3])
        for i, num in enumerate(nums):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                temp_sum = nums[left] + nums[right] + num
                if temp_sum == target:
                    return temp_sum
                dist = abs(temp_sum - target)
                if dist < target:
                    left += 1
                else:
                    right -= 1
                    
        return best





CASES = [
    # (args, expected)
    (([-1, 2, 1, -4], 1), 2),
    (([0, 0, 0], 1), 0),
    # (([1, 1, 1], 0), 3),
    # (([5, 5, 5, 5], 100), 15),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.threeSumClosest(*args)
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
