"""
LC 162 — Find Peak Element  [Medium]
https://leetcode.com/problems/find-peak-element/
"""
from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1 
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[mid + 1]:
                left = mid + 1
            else:
                right = mid
        return left



# Odpowiedzi może być kilka — test przechodzi, jeśli zwrócony indeks jest
# dowolnym poprawnym szczytem (nums[-1] = nums[n] = -∞, jak w treści).
CASES = [
    # (args,)
    (([1, 2, 3, 1],),),
    (([1, 2, 1, 3, 5, 6, 4],),),
    (([1],),),
    (([2, 1],),),
    (([1, 2],),),
]


def is_peak(nums, i):
    if not isinstance(i, int) or not 0 <= i < len(nums):
        return False
    left = nums[i - 1] if i > 0 else float("-inf")
    right = nums[i + 1] if i < len(nums) - 1 else float("-inf")
    return left < nums[i] > right


import traceback


def run():
    s, failed = Solution(), 0
    for i, (args,) in enumerate(CASES, 1):
        try:
            got = s.findPeakElement(*args)
        except Exception as e:
            traceback.print_exc()
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if is_peak(args[0], got):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r} (nie jest szczytem)  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
