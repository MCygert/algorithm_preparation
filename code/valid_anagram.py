"""
LC 242 — Valid Anagram  [Easy]
https://leetcode.com/problems/valid-anagram/
"""


from itertools import count


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_letters = {}
        for letter in s:
            if 0 == count_letters.get(letter, 0):
                count_letters[letter] = 1
            else:
                count_letters[letter] = count_letters.get(letter) + 1

        for letter in t:
            count_letters[letter] =count_letters.get(letter, 0) - 1
        for _ , value in count_letters.items():
            if value != 0:
                return False
        return True
            


CASES = [
    # (args, expected)
    (("anagram", "nagaram"), True),
    (("rat", "car"), False),
    (("a", "a"), True),
    (("aaa", "aaa"), True),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isAnagram(*args)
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
