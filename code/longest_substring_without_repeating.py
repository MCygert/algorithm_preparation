"""
LC 3 — Longest Substring Without Repeating Characters  [Medium]
https://leetcode.com/problems/longest-substring-without-repeating-characters/
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_characters = {}
        left = 0
        longest = 0
        for i, letter in enumerate(s):
            if letter in seen_characters and seen_characters[letter] >= left:
                left = seen_characters[letter] + 1
            seen_characters[letter] = i
            longest = max(longest, i - left + 1)
        return longest



CASES = [
    # (args, expected)
    (("abba",), 2),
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
