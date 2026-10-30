"""
LC 202 — Happy Number  [Easy]
https://leetcode.com/problems/happy-number/
"""


class Solution:
    def isHappy(self, n: int) -> bool:
        number_count = {}
        while number_count.get(n, 0) <= 2:
            n = self.sum_all_digits(str(n))
            if n == 1:
                return True
            number_count[n] = number_count.get(n, 0) + 1
        return False

    def sum_all_digits(self, n: str) -> int:
        all_numbers_to_power = [int(number)**2 for number in n]
        return sum(all_numbers_to_power)


CASES = [
    # (args, expected)
    ((19,), True),
    ((2,), False),
    ((1,), True),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isHappy(*args)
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
