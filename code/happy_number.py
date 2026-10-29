"""
LC 202 — Happy Number  [Easy]
https://leetcode.com/problems/happy-number/
"""


class Solution:
    def isHappy(self, n: int) -> bool:
        cache = {}
        first_number = n
        while cache.get(first_number, 0) < 2:
            multiplied_number = self.sum_digits(first_number)
            if multiplied_number == 1:
                return True
            first_number = multiplied_number
            cache[multiplied_number] = cache.get(multiplied_number, 0) + 1
        return False

    def sum_digits(self, nums: int) -> int:
        digit_list = str(nums)
        total = 0
        for number in digit_list:
            total += int(number) ** 2

        return total 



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
