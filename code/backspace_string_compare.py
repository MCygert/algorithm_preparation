"""
LC 844 — Backspace String Compare  [Easy]
https://leetcode.com/problems/backspace-string-compare/
"""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        reader_s = 0
        reader_t = 0
        while reader_s <= len(s) - 1:
            if s[reader_s] == "#":
                if reader_s == 0:
                    s = s[:reader_s] + s[reader_s+1:]
                else:
                    s = s[:reader_s-1] + s[reader_s+1:]
                    reader_s -= 1
            else:
                reader_s += 1
        while reader_t <= len(t) - 1:
            if t[reader_t] == "#":
                if reader_t == 0:
                    t = t[:reader_t] + t[reader_t+1:]
                else:
                    t = t[:reader_t-1] + t[reader_t+1:]
                    reader_t -= 1
            else:
                reader_t += 1
        return s == t


CASES = [
    # (args, expected)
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
