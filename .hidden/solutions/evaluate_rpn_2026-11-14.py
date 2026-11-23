"""
LC 150 — Evaluate Reverse Polish Notation  [Medium]
https://leetcode.com/problems/evaluate-reverse-polish-notation/
"""
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: int(a / b),
        }
        stack = []
        for t in tokens:
            if t in ops:
                second_number = stack.pop()
                first_number = stack.pop()
                stack.append(ops[t](first_number, second_number))
            else:
                stack.append(int(t))
        return stack[0]


CASES = [
    # (args, expected)
    ((["4","13","5","/","+"],), 6),
    ((["2", "1", "+", "3", "*"],), 9),
    ((["4", "13", "5", "/", "+"],), 6),
    ((["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"],), 22),
    ((["7"],), 7),
    ((["-42"],), -42),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.evalRPN(list(args[0]))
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
