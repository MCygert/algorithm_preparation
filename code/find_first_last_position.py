"""
LC 34 — Find First and Last Position of Element in Sorted Array  [Medium]
https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
"""
from typing import List


class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left, right = 0, len(nums) - 1 
        while left <= right:
            mid = left + (right - left) // 2 
            if nums[mid] == target:
                target_left = mid
                target_right = mid
                while target_left > 0 and nums[target_left - 1] == target:
                    target_left -= 1
                while target_right < len(nums) - 1 and nums[target_right + 1] == target:
                    target_right += 1
                return [target_left, target_right]
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        return [-1, -1]






CASES = [
    # (args, expected)
    (([5, 7, 7, 8, 8, 10], 8), [3, 4]),
    (([5, 7, 7, 8, 8, 10], 6), [-1, -1]),
    (([], 0), [-1, -1]),
    (([1], 1), [0, 0]),
    (([2, 2, 2, 2], 2), [0, 3]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.searchRange(*args)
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
