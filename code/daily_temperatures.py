"""
LC 739 — Daily Temperatures  [Medium]
https://leetcode.com/problems/daily-temperatures/
"""
from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        # for i, num in enumerate(temperatures):
        #     if stack:
        #         index = stack[-1]
        #         while temperatures[index] < num and stack:
        #             result[index] = i - index
        #             stack.pop()
        #             if stack:
        #                 index = stack[-1]
        #         stack.append(i)
        #     stack.append(i)
        # return result
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                j = stack.pop()
                result[j] = i - j
            stack.append(i)
        return result




CASES = [
    # (args, expected)
    (([73, 74, 75, 71, 69, 72, 76, 73],), [1, 1, 4, 2, 1, 1, 0, 0]),
    (([30, 40, 50, 60],), [1, 1, 1, 0]),
    (([30, 60, 90],), [1, 1, 0]),
    (([50],), [0]),
    (([70, 70, 70],), [0, 0, 0]),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.dailyTemperatures(*args)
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
