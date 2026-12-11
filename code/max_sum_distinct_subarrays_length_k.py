"""
LC 2461 — Maximum Sum of Distinct Subarrays With Length K  [Medium]
https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/
"""
from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        actual_subarray = 0
        best = 0
        count = {}
        for right, num in enumerate(nums):
            count[num] = count.get(num, 0) + 1
            actual_subarray += num

            if right >= k:
                number_to_be_removed = nums[right - k]
                count[number_to_be_removed] = count[number_to_be_removed] - 1


                actual_subarray -= number_to_be_removed
                if count[number_to_be_removed] == 0:
                    del count[number_to_be_removed]

            if right >= k - 1 and len(count) == k:
                best = max(best, actual_subarray)
        return best







CASES = [
    # (args, expected)
    (([1, 5, 4, 2, 9, 9, 9], 3), 15),
    (([4, 4, 4], 3), 0),
    (([5], 1), 5),
    (([7, 7, 7, 7], 1), 7),
    (([1, 2, 3], 3), 6),
]


import traceback


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maximumSubarraySum(*args)
        except Exception as e:
            traceback.print_exc()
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
