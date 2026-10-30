"""
LC 1456 — Maximum Number of Vowels in a Substring of Given Length  [Medium]
https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/
"""


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        set_of_vowels = {'a', 'e', 'i', 'o','u'}
        highset_number_of_vowels = sum([s[i] in set_of_vowels for i in range(0, k)])
        temporary_highest = highset_number_of_vowels
        for end in range(k, len(s)):
            temporary_highest += (s[end] in set_of_vowels) - (s[end - k] in set_of_vowels)
            highset_number_of_vowels= max(highset_number_of_vowels, temporary_highest)
        return highset_number_of_vowels


CASES = [
    # (args, expected)
    (("bcdfgaei", 3), 3),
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
