"""
LC 443 — String Compression  [Medium]
https://leetcode.com/problems/string-compression/
"""
from typing import List


class Solution:
    def compress(self, chars: List[str]) -> int:
        write = 0
        read = 0
        while read < len(chars):
            current_char = chars[read]
            group_start = read
            while read < len(chars) and chars[read] == current_char:
                read += 1
            chars[write] = current_char
            write += 1
            group_length = read - group_start
            if group_length > 1:
                for digit in str(group_length):
                    chars[write] = digit
                    write += 1
        return write


        



# Funkcja modyfikuje `chars` w miejscu i zwraca nową długość; test sprawdza
# zwróconą długość i pierwsze `długość` elementów `chars` (reszta dowolna).
# Treść wymaga O(1) dodatkowej pamięci.
CASES = [
    # (chars, expected prefix)
    (["a", "a", "b", "b", "c", "c", "c"], ["a", "2", "b", "2", "c", "3"]),
    (["a"], ["a"]),
    (["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"], ["a", "b", "1", "2"]),
    (["a", "a"], ["a", "2"]),
    (["a", "b"], ["a", "b"]),
]


import traceback


def run():
    s, failed = Solution(), 0
    for i, (chars, expected) in enumerate(CASES, 1):
        arg = list(chars)
        try:
            got = s.compress(arg)
        except Exception as e:
            traceback.print_exc()
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == len(expected) and arg[:got] == expected:
            print(f"test_{i}: OK")
        else:
            prefix = arg[:got] if isinstance(got, int) else arg
            print(f"test_{i}: FAIL  got={got!r}, chars[:got]={prefix!r}  expected={len(expected)}, {expected!r}  args={chars!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
