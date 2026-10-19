"""
LC 75 — Sort Colors  [Medium]
https://leetcode.com/problems/sort-colors/

Wg treści LC: sortuj w miejscu (in-place), bez bibliotecznej funkcji sortującej.
"""
from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        left = 0
        right = len(nums) - 1
        comparator = 0
        while comparator <= right:
            if nums[comparator] == 0:
                nums[comparator], nums[left] = nums[left], nums[comparator]
                left += 1
                comparator += 1
            elif nums[comparator] == 2:
                nums[comparator], nums[right] = nums[right], nums[comparator]
                right -= 1
            else:
                comparator += 1




CASES = [
    # (args, expected)
    (([1,2,0],), [0,1,2]),
    (([2, 0, 2, 1, 1, 0],), [0, 0, 1, 1, 2, 2]),
    (([2, 0, 1],), [0, 1, 2]),
    (([1],), [1]),
    (([0],), [0]),
    (([2, 2, 2],), [2, 2, 2]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        # Funkcja nic nie zwraca — porównujemy zawartość listy PO wywołaniu.
        nums = list(args[0])
        try:
            s.sortColors(nums)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if nums == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={nums!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
