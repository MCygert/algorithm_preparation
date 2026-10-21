"""
LC 881 — Boats to Save People  [Medium]
https://leetcode.com/problems/boats-to-save-people/

people[i] = waga i-tej osoby, limit = maksymalny udźwig jednej łodzi.
Każda łódź zabiera NAJWYŻEJ 2 osoby, o ile suma ich wag <= limit.
Zwróć minimalną liczbę łodzi potrzebną do przewiezienia wszystkich.
Ograniczenia: 1 <= len(people) <= 5 * 10^4, 1 <= people[i] <= limit <= 3 * 10^4.
"""
from typing import List


class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        number_of_boats = 0
        people.sort()
        left = 0
        right = len(people) - 1
        while left <= right:
            total_weight = people[left] + people[right]
            if total_weight > limit:
                number_of_boats += 1
                right -= 1
            else:
                number_of_boats += 1
                right -= 1
                left += 1
        return number_of_boats



CASES = [
    # (args, expected)
    (([1, 2], 3), 1),
    (([3, 2, 2, 1], 3), 3),
    (([3, 5, 3, 4], 5), 4),
    (([1], 1), 1),
    (([2, 2, 2], 4), 2),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.numRescueBoats(list(args[0]), args[1])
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
