"""
LC 1208 — Get Equal Substrings Within Budget  [Medium]
https://leetcode.com/problems/get-equal-substrings-within-budget/
"""


class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        left = 0
        best = 0
        actual_cost = 0
        for i, letter in enumerate(s):
            actual_cost += abs(ord(letter) - ord(t[i]))
            while actual_cost > maxCost:
                  actual_cost -= abs(ord(s[left]) - ord(t[left]))
                  left += 1
            best=max((i-left)+1, best)

        return best


CASES = [
    # (args, expected)
    (("abcd", "bcdf", 3), 3),
    (("abcd", "cdef", 3), 1),
    (("abcd", "acde", 0), 1),
    (("a", "a", 0), 1),
    (("a", "b", 0), 0),
    (("aaa", "aaa", 0), 3),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.equalSubstring(*args)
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
