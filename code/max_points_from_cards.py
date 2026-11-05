"""
LC 1423 — Maximum Points You Can Obtain from Cards  [Medium]
https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/
"""
from typing import List


class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        window = k 
        maximum_value = sum([cardPoints[i] for i in range(window)])
        actual = maximum_value 
        for i in range(1, window + 1):
            actual += cardPoints[-i] - cardPoints[window - i]
            maximum_value = max(actual, maximum_value)
        return maximum_value

        


CASES = [
    # (args, expected)
    (([1, 2, 3, 4, 5, 6, 1], 3), 12),
    (([2, 2, 2], 2), 4),
    (([9, 7, 7, 9, 7, 7, 9], 7), 55),
    (([5], 1), 5),
    (([1, 1, 1, 1], 4), 4),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxScore(list(args[0]), args[1])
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
