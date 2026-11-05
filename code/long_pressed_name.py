"""
LC 925 — Long Pressed Name  [Easy]
https://leetcode.com/problems/long-pressed-name/
"""


class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        name_pointer = 0
        typed_pointer = 0
        while name_pointer < len(name) and typed_pointer < len(typed):
            if name[name_pointer] == typed[typed_pointer]:
                name_pointer += 1
                typed_pointer += 1
            else:
                while typed_pointer < len(typed) and typed_pointer > 0 and typed[typed_pointer - 1] == typed[typed_pointer]:
                    typed_pointer += 1
                if typed_pointer > len(typed) - 1 or typed[typed_pointer] != name[name_pointer]:
                    return False
        while typed_pointer < len(typed) and typed[typed_pointer - 1] == typed[typed_pointer]:
                    typed_pointer += 1 
        return name_pointer == len(name) and typed_pointer == len(typed)
            




CASES = [
    # (args, expected)
    (("alex", "ale"), False),
    (("alex", "aaleex"), True),
    (("saeed", "ssaaedd"), False),
    (("a", "a"), True),
    (("a", "b"), False),
    (("aaa", "aaaa"), True),
]


def run():
    s, failed = Solution(), 0
    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.isLongPressedName(*args)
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
