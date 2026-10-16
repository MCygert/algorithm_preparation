"""
LC 844 — Backspace String Compare  [Easy]
https://leetcode.com/problems/backspace-string-compare/
"""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        skip_s = 0
        skip_t = 0
        read_s = len(s) - 1
        read_t = len(t) - 1
        while read_s >= 0 or read_t >= 0:
            while read_s >= 0:
                if s[read_s] == "#":
                    skip_s += 1
                elif skip_s > 0:
                    skip_s -= 1
                else:
                    break
                read_s -= 1

            while read_t >= 0:
                if t[read_t] == "#":
                    skip_t += 1
                elif skip_t > 0:
                    skip_t -= 1
                else:
                    break
                read_t-= 1
            if read_t < 0 and read_s < 0:
                return True
            if read_t < 0 or read_s < 0:
                return False
            if s[read_s] != t[read_t]:
                return False
            read_s -= 1
            read_t -= 1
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
