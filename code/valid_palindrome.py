"""
LC 125 — Valid Palindrome  [Easy]
https://leetcode.com/problems/valid-palindrome/
"""


from curses.ascii import isalnum


class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) < 2:
            return True
        left = 0
        right = len(s) - 1
        while left <= right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True



CASES = [
    # (args, expected)
    (("A man, a plan, a canal: Panama",), True),
    (("race a car",), False),
    ((" ",), True),
    (("",), True),
    (("a",), True),
    (("aaaa",), True),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isPalindrome(*args)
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
