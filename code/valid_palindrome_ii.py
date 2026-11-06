"""
LC 680 — Valid Palindrome II  [Easy]
https://leetcode.com/problems/valid-palindrome-ii/
"""


class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1 
        skipped = False
        while left <= right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            elif s[right] != s[left]:
                if skipped == False:
                    if left + 1 < len(s) and s[left+1] == s[right] and skipped == False:
                        left += 1
                    elif right-1 > 0 and s[left] == s[right-1] and skipped == False:
                        right -= 1
                    skipped = True
                else:
                    return False
        return True


CASES = [
    # (args, expected)
    (("ababb",), False),
    (("aba",), True),
    (("abca",), True),
    (("abc",), False),
    (("a",), True),
    (("aaaa",), True),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.validPalindrome(*args)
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
