"""
LC 350 — Intersection of Two Arrays II  [Easy]
https://leetcode.com/problems/intersection-of-two-arrays-ii/
"""
from typing import List


class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        number_keeper = {}
        result = []
        for nums in nums1:
            number_keeper[nums] = number_keeper.get(nums, 0) + 1 
        for nums in nums2:
            if number_keeper.get(nums, 0) > 0:
                result.append(nums) 
                number_keeper[nums] = number_keeper.get(nums, 0) - 1
        return result




# Kolejność wyniku nie ma znaczenia — porównujemy posortowane listy.
CASES = [
    # (args, expected)
    (([1, 2, 2, 1], [2, 2]), [2, 2]),
    (([4, 9, 5], [9, 4, 9, 8, 4]), [4, 9]),
    (([1], [1]), [1]),
    (([1], [2]), []),
    (([3, 3, 3], [3, 3, 3]), [3, 3, 3]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.intersect(list(args[0]), list(args[1]))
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
