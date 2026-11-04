"""
LC 345 — Reverse Vowels of a String  [Easy]
https://leetcode.com/problems/reverse-vowels-of-a-string/
"""


class Solution:
    def reverseVowels(self, s: str) -> str:
        s_list = list(s)
        left = 0 
        right = len(s) - 1
        vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
        while left < right:
            if s_list[right] in vowels and s_list[left] in vowels:
                s_list[left], s_list[right] = s_list[right], s_list[left]
                left += 1
                right -= 1
            elif s_list[right] in vowels:
                left += 1
            else:
                right -= 1
        return "".join(s_list)




CASES = [
    # (args, expected)
    (("IceCreAm",), "AceCreIm"),
    (("leetcode",), "leotcede"),
    (("",), ""),
    (("a",), "a"),
    (("aaa",), "aaa"),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.reverseVowels(*args)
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
