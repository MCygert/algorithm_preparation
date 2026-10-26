"""
LC 844 — Backspace String Compare  [Easy]
https://leetcode.com/problems/backspace-string-compare/
"""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s_reader = len(s) - 1
        t_reader = len(t) - 1
        s_skip = 0
        t_skip = 0
        while s_reader >= 0 or t_reader >= 0:
            while s_reader >= 0:
                if s[s_reader] == "#":
                    s_skip += 1
                elif s_skip > 0:
                    s_skip -= 1
                else:
                    break
                s_reader -= 1

            while t_reader >= 0:
                if t[t_reader] == "#":
                    t_skip += 1
                elif t_skip > 0:
                    t_skip -= 1
                else:
                    break
                t_reader -= 1

            if t_reader < 0 or s_reader < 0:
                return s_reader < 0 and t_reader < 0
            if s[s_reader] != t[t_reader]:
                return False
            s_reader -= 1
            t_reader -= 1
        return True





CASES = [
    # (args, expected)
    (('a', 'aa'), False),
    (('bbbextm', 'bbb#extm'), False),
    (('xy#z', 'z'), False),
    (("ab#c", "ad#c"), True),
    (("ab##", "c#d#"), True),
    (("a#c", "b"), False),
    (("a", "a"), True),
    (("a", "b"), False),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.backspaceCompare(*args)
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
