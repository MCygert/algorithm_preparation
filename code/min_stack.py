"""
LC 155 — Min Stack  [Medium]
https://leetcode.com/problems/min-stack/
"""


class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.min_stack and val < self.min_stack[-1]:
            self.min_stack.append(val)
        else:
            if self.min_stack:
                self.min_stack.append(self.min_stack[-1])
            else:
                self.min_stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


CASES = [
    # (operations, arguments, expected outputs) — format jak na LeetCode;
    # pierwsza operacja to konstruktor, None = metoda nic nie zwraca
    (
        ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
        [[], [-2], [0], [-3], [], [], [], []],
        [None, None, None, None, -3, None, 0, -2],
    ),
    (
        ["MinStack", "push", "top", "getMin"],
        [[], [5], [], []],
        [None, None, 5, 5],
    ),
    (
        ["MinStack", "push", "push", "push", "getMin", "pop", "getMin", "top"],
        [[], [7], [7], [7], [], [], [], []],
        [None, None, None, None, 7, None, 7, 7],
    ),
]


def execute(ops, args):
    out, obj = [], None
    for op, a in zip(ops, args):
        if op == "MinStack":
            obj = MinStack(*a)
            out.append(None)
        else:
            out.append(getattr(obj, op)(*a))
    return out


import traceback


def run():
    failed = 0
    for i, (ops, args, expected) in enumerate(CASES, 1):
        try:
            got = execute(ops, args)
        except Exception as e:
            traceback.print_exc()
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  ops={ops!r}  args={args!r}")
            failed += 1
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")


if __name__ == "__main__":
    run()

# --- HIDDEN ---
