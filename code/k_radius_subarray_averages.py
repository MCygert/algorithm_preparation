"""
LC 2090 — K Radius Subarray Averages  [Medium]
https://leetcode.com/problems/k-radius-subarray-averages/
"""
from typing import List


class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        window_size = 2 * k + 1
        results = [-1] * len(nums)
        window_sum = 0
        for end, value in enumerate(nums):
            window_sum += value
            if end >= window_size:
                window_sum -= nums[end - window_size]
            if end >= window_size - 1:
                results[end - k] = window_sum // window_size
        return results
            



CASES = [
    # (args, expected)
    (([7, 4, 3, 9, 1, 8, 5, 2, 6], 3), [-1, -1, -1, 5, 4, 4, -1, -1, -1]),
    (([100000], 0), [100000]),
    (([8], 100000), [-1]),
    (([2, 2, 2], 1), [-1, 2, -1]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.getAverages(list(args[0]), args[1])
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
