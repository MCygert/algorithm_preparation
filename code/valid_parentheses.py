"""
LC 20 — Valid Parentheses  [Easy]
https://leetcode.com/problems/valid-parentheses/
"""


from collections import deque


class Solution:
    def isValid(self, s: str) -> bool:
        queue = deque()
        corresponding = {'}': '{', ']':'[', ')':'('}
        for char in s:
            if char in corresponding and len(queue) > 0:
                if queue.pop() != corresponding[char]:
                    return False
            else:
                queue.append(char)
        return len(queue) == 0

            


CASES = [
    # (args, expected)
    (("()",), True),
    (("()[]{}",), True),
    (("(]",), False),
    (("([])",), True),
    (("([)]",), False),
    (("(",), False),
    (("((((",), False),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isValid(*args)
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
