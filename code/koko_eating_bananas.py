"""
LC 875 — Koko Eating Bananas  [Medium]
https://leetcode.com/problems/koko-eating-bananas/
"""
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left != right:
            hours_of_eating = 0
            distance = (right - left) // 2
            mid = left + distance
            for bananas in piles:
                hours_of_eating += bananas // mid
                if bananas % mid != 0:
                    hours_of_eating += 1
            if hours_of_eating <= h:
                right = mid
            else:
                left = mid + 1
        return right



CASES = [
    # (args, expected)
    (([3, 6, 7, 11], 8), 4),
    (([30, 11, 23, 4, 20], 5), 30),
    (([30, 11, 23, 4, 20], 6), 23),
    (([1], 1), 1),
    (([5, 5, 5], 3), 5),
]


import traceback


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.minEatingSpeed(*args)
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
