"""
LC 128 — Longest Consecutive Sequence  [Medium]
https://leetcode.com/problems/longest-consecutive-sequence/
"""
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_of_numbers = set(nums)
        lowest_numbers = []
        longest_sequence = 0
        for number in set_of_numbers:
            if (number - 1) in set_of_numbers:
                continue
            else:
                lowest_numbers.append(number)
        for number in lowest_numbers:
            temporary_sequence = 1
            temporary_lowest = number
            while (temporary_lowest + 1) in set_of_numbers:
                temporary_lowest += 1
                temporary_sequence += 1
            if temporary_sequence > longest_sequence:
                longest_sequence = temporary_sequence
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
