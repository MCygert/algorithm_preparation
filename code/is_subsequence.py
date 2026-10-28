"""
LC 392 — Is Subsequence  [Easy]
https://leetcode.com/problems/is-subsequence/
"""


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s_reader = 0
        t_reader = 0
        while s_reader < len(s) and t_reader < len(t):
            if s[s_reader] == t[t_reader]:
                s_reader += 1
            t_reader += 1
        return s_reader == len(s)



CASES = [
    # (args, expected)
    (("abc", "ahbgdc"), True),
    (("axc", "ahbgdc"), False),
    (("", ""), True),
    (("", "abc"), True),
    (("abc", ""), False),
    (("a", "a"), True),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isSubsequence(*args)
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
