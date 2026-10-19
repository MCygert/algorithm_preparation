"""
LC 977 — Squares of a Sorted Array  [Easy]
https://leetcode.com/problems/squares-of-a-sorted-array/

Follow-up z treści LC: rozwiązanie w czasie O(n).
"""
from typing import List


class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        lowest_number = abs(nums[0])
        index_of_number_nearest_zero = 0
        results = []
        for i in range(len(nums)):
            if abs(nums[i]) < lowest_number:
                index_of_number_nearest_zero = i
                lowest_number = abs(nums[i])
        left = index_of_number_nearest_zero
        right = index_of_number_nearest_zero + 1
        while (left >= 0) or (right <= (len(nums) - 1)):
            if right > (len(nums) - 1) and left >= 0:
                results.append(nums[left]**2)
                left -= 1
            elif left < 0 and right <= len(nums) - 1:
                results.append(nums[right]**2)
                right += 1
            elif abs(nums[right]) < abs(nums[left]):
                results.append(nums[right]**2)
                right += 1
            else:
                results.append(nums[left]**2)
                left -= 1
        return results



CASES = [
    # (args, expected)
    (([-4, -1, 0, 3, 10],), [0, 1, 9, 16, 100]),
    (([-7, -3, 2, 3, 11],), [4, 9, 9, 49, 121]),
    (([5],), [25]),
    (([2, 2, 2],), [4, 4, 4]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.sortedSquares(list(args[0]))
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
