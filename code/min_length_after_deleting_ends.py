"""
LC 1750 — Minimum Length of String After Deleting Similar Ends  [Medium]
https://leetcode.com/problems/minimum-length-of-string-after-deleting-similar-ends/
"""


class Solution:
    def minimumLength(self, s: str) -> int:
        left = 0
        right = len(s) - 1
        while left < right and s[left] == s[right]:
            c = s[left]
            while left <= right and s[left] == c:
                left += 1
            while right > left and s[right] == c:
                right -= 1
        return right - left + 1


CASES = [
    # (args, expected)
    (("ca",), 2),
    (("cabaabac",), 0),
    (("aabccabba",), 3),
    (("a",), 1),
    (("aaaa",), 0),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.minimumLength(*args)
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
