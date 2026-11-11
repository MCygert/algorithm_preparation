"""
LC 3 — Longest Substring Without Repeating Characters  [Medium]
https://leetcode.com/problems/longest-substring-without-repeating-characters/
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        total = 0
        used_characters = {}
        for end, letter in enumerate(s):
            if letter in used_characters and used_characters[letter] >= left:
                left = used_characters[letter] + 1
            used_characters[letter] = end
            total = max(total, (end- left + 1))
        return total




CASES = [
    # (args, expected)
    (("abcabcbb",), 3),
    (("bbbbb",), 1),
    (("pwwkew",), 3),
    (("",), 0),
    (("a",), 1),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.lengthOfLongestSubstring(*args)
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
