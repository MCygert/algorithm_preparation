"""
LC 1679 — Max Number of K-Sum Pairs  [Medium]
https://leetcode.com/problems/max-number-of-k-sum-pairs/

nums = tablica liczb całkowitych, k = liczba całkowita.
Jedna operacja: wybierz dwie liczby z tablicy, których suma wynosi k,
i usuń je z tablicy.
Zwróć maksymalną liczbę operacji, jaką można wykonać.
Ograniczenia: 1 <= len(nums) <= 10^5, 1 <= nums[i] <= 10^9, 1 <= k <= 10^9.
"""
from typing import List


class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        right = len(nums) - 1
        result = 0
        while left < right:
            total = nums[left] + nums[right]
            if total == k:
                result += 1
                left += 1
                right -= 1
            elif total > k:
                right -= 1
            else:
                left += 1
        return result





CASES = [
    # (args, expected)
    (([1, 2, 3, 4], 5), 2),
    (([3, 1, 3, 4, 3], 6), 1),
    (([1], 2), 0),
    (([2, 2, 2, 2], 4), 2),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxOperations(list(args[0]), args[1])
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
