"""
LC 1047 — Remove All Adjacent Duplicates In String  [Easy]
https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/
"""


from collections import deque


class Solution:
    def removeDuplicates(self, s: str) -> str:
        queue = deque()
        for letter in s:
            if len(queue) > 0 and queue[-1] == letter:
                queue.pop()
            else:
                queue.append(letter)
        return "".join(queue)


CASES = [
    # (args, expected)
    (("abbaca",), "ca"),
    (("azxxzy",), "ay"),
    (("a",), "a"),
    (("aaaa",), ""),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.removeDuplicates(*args)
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
