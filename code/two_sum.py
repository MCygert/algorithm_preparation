"""
LC 1 — Two Sum  [Easy]
https://leetcode.com/problems/two-sum/
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        missing = {}
        for i, num in enumerate(nums):
            if num in missing:
                return [i, missing[num]]
            leftover = target - num
            missing[leftover] = i
        return []



# Kolejność dwóch indeksów w wyniku nie ma znaczenia —
# porównujemy po posortowaniu. Każde wejście ma dokładnie jedno rozwiązanie.
CASES = [
    # (args, expected)
    (([2, 7, 11, 15], 9), [0, 1]),
    (([3, 2, 4], 6), [1, 2]),
    (([3, 3], 6), [0, 1]),
    (([1, 2], 3), [0, 1]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.twoSum(list(args[0]), args[1])
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got is not None and sorted(got) == sorted(expected):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
