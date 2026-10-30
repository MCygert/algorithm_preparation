"""
LC 128 — Longest Consecutive Sequence  [Medium]
https://leetcode.com/problems/longest-consecutive-sequence/
"""
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_without_duplicates = set(nums)
        longest_sequence = 0
        for num in nums_without_duplicates:
            if (num - 1) not in nums_without_duplicates:
                temp_sequence = 1
                lowest_number = num
                while (lowest_number + 1) in nums_without_duplicates:
                    lowest_number += 1 
                    temp_sequence += 1
                longest_sequence = max(longest_sequence, temp_sequence)
        return longest_sequence



CASES = [
    # (args, expected)
    (([100, 4, 200, 1, 3, 2],), 4),
    (([0, 3, 7, 2, 5, 8, 4, 6, 0, 1],), 9),
    (([1, 0, 1, 2],), 3),
    (([],), 0),
    (([5],), 1),
    (([7, 7, 7],), 1),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.longestConsecutive(list(args[0]))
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
