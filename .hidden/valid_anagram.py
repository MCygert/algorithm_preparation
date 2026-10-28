"""
LC 242 — Valid Anagram — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: ("ab", "a") — różne długości; łapie sprawdzanie tylko w jedną stronę
  („każda litera t jest w s”).
- test_2: ("aab", "abb") — ten sam zbiór liter, inne liczności; łapie
  porównanie `set(s) == set(t)`.
- test_3: ("aacc", "ccac") — ta sama długość i zbiór liter, inne liczności.
- test_4: ("abc", "cba") — odwrócony napis; łapie porównanie pozycja po pozycji.
- test_5: ("a", "b") — jeden znak, różny.
- test_6: ("xyzzy", "zyzxy") — powtórzenia rozrzucone po napisie.
- test_7 (perf): len = 5 * 10^5 — usuwanie znaków z listy / napisu w pętli
  (`list.remove`, `str.replace(c, "", 1)`) to O(n^2).
  (Większe niż ograniczenia LC, żeby O(n^2) w C było widać w czasie.)
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "valid_anagram.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (("ab", "a"), False),
    (("aab", "abb"), False),
    (("aacc", "ccac"), False),
    (("abc", "cba"), True),
    (("a", "b"), False),
    (("xyzzy", "zyzxy"), True),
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

    # test wydajnościowy
    t_idx = len(CASES) + 1
    random.seed(42)
    n = 500_000
    first = [random.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(n)]
    second = first[:]
    random.shuffle(second)
    a, b = "".join(first), "".join(second)
    start = time.perf_counter()
    try:
        got = s.isAnagram(a, b)
    except Exception as e:
        print(f"test_{t_idx}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got is not True:
            print(f"test_{t_idx}: FAIL  got={got!r}  expected=True")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t_idx}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t_idx}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
