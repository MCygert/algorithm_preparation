"""
LC 986 — Interval List Intersections  [Medium]
https://leetcode.com/problems/interval-list-intersections/
"""
from typing import List


class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        result = []
        i = j = 0
        while i < len(firstList) and j < len(secondList):
            start = max(firstList[i][0], secondList[j][0])
            end = min(firstList[i][1], secondList[j][1])
            if start <= end:
                result.append([start,end])
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1
        return result



CASES = [
    # (args, expected)
    (([[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]),
     [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]),
    (([[1, 3], [5, 9]], []), []),
    (([], []), []),
    (([[1, 5]], [[1, 5]]), [[1, 5]]),
]


import traceback


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.intervalIntersection(*args)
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
