"""
LC 1456 — Maximum Number of Vowels in a Substring of Given Length  [Medium]
https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/
"""


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        highest_total = 0
        vowels = {'a', 'e', 'i', 'o', 'u'}
        current_total = 0
        for end in range(len(s)):
            current_total += s[end] in vowels
            if end >= k:
                current_total -= s[end - k] in vowels
            if end >= k - 1:
                highest_total = max(current_total, highest_total)
        return highest_total






CASES = [
    # (args, expected)
    (("abciiidef", 3), 3),
    (("aeiou", 2), 2),
    (("leetcode", 3), 2),
    (("a", 1), 1),
    (("b", 1), 0),
    (("aaaa", 4), 4),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxVowels(*args)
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
