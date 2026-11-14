"""
LC 904 — Fruit Into Baskets  [Medium]
https://leetcode.com/problems/fruit-into-baskets/
"""
from typing import List


class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        seen = {}
        left = 0
        longest = 0
        for i, num in enumerate(fruits):
            seen[num] = i
            if len(seen) > 2:
                lowest_index = min(seen, key=seen.get)
                left = seen[lowest_index] + 1
                del seen[lowest_index]
            longest = max(i - left + 1, longest)
        return longest
            



CASES = [
    # (args, expected)
    (([1, 2, 1, 2, 3],), 4),
    (([1, 2, 1],), 3),
    (([0, 1, 2, 2],), 3),
    (([1, 2, 3, 2, 2],), 4),
    (([5],), 1),
    (([3, 3, 3],), 3),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.totalFruit(*args)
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
