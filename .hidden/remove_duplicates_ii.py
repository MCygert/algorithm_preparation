"""
LC 80 — Remove Duplicates from Sorted Array II — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 2, 3] — brak duplikatów; łapie rozwiązania, które gubią
  elementy albo źle liczą k, gdy nic nie trzeba usuwać.
- test_2: [1, 1] — dokładnie dwa takie same; granica „wolno 2".
- test_3: [1, 1, 1, 2, 2, 2, 3, 3, 3] — wiele grup po 3; łapie porównywanie
  z elementem z oryginalnej tablicy, który został już nadpisany.
- test_4: [-3, -3, -3, -1, 0, 0, 0, 0, 5] — ujemne liczby i zero; łapie
  sztuczne wartości-wartowniki (np. -1 / 0 jako „brak poprzedniego").
- test_5: [1, 2, 2, 2, 2, 2] — długa seria na końcu; łapie off-by-one
  w warunku stopu / pominięcie ostatniego elementu.
- test_6 (perf): n = 300_000 posortowanych, dużo duplikatów — usuwanie
  w środku listy (pop/del/remove) w pętli to O(n^2) i nie zmieści się w limicie.
- test_7 (reguła z treści): wynik musi być w tej samej liście nums
  (in-place) — sprawdzane przez to, że runner czyta nums po wywołaniu.
"""
import random
import re
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "remove_duplicates_ii.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 3],), [1, 2, 3]),
    (([1, 1],), [1, 1]),
    (([1, 1, 1, 2, 2, 2, 3, 3, 3],), [1, 1, 2, 2, 3, 3]),
    (([-3, -3, -3, -1, 0, 0, 0, 0, 5],), [-3, -3, -1, 0, 0, 5]),
    (([1, 2, 2, 2, 2, 2],), [1, 2, 2]),
]


def reference(nums):
    out = []
    for x in nums:
        if len(out) < 2 or out[-2] != x:
            out.append(x)
    return out


def check(s, i, nums, expected):
    try:
        k = s.removeDuplicates(nums)
    except Exception as e:
        print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
        return False
    if k == len(expected) and nums[:k] == expected:
        return True
    shown = nums[:k] if isinstance(k, int) else nums
    if len(expected) > 20:
        what = "k się zgadza, ale nums[:k] nie" if k == len(expected) else f"got k={k!r}  expected k={len(expected)}"
        print(f"test_{i}: FAIL  {what}")
    else:
        print(f"test_{i}: FAIL  got k={k!r} prefix={shown!r}  expected k={len(expected)} prefix={expected!r}")
    return False


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        if check(s, i, list(args[0]), expected):
            print(f"test_{i}: OK")
        else:
            failed += 1

    # test wydajnościowy
    n = len(CASES) + 1
    random.seed(42)
    big = sorted(random.randint(-10_000, 10_000) for _ in range(300_000))
    expected = reference(big)
    start = time.perf_counter()
    ok = check(s, n, big, expected)
    elapsed = time.perf_counter() - start
    if not ok:
        failed += 1
    elif elapsed > 1.0:
        print(f"test_{n}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
        failed += 1
    else:
        print(f"test_{n}: OK  ({elapsed:.3f}s)")

    # in-place: ta sama lista musi zawierać wynik (sprawdzone wyżej);
    # dodatkowo kod nie może przypisywać nowej listy do nums
    n += 1
    with open(_target, encoding="utf-8") as f:
        source = f.read().split("CASES = [")[0]
    if re.search(r"\bnums\s*=(?!=)", source):
        print(f"test_{n}: FAIL  `nums = ...` tworzy nową listę — wynik musi być w oryginalnej (in-place)")
        failed += 1
    else:
        print(f"test_{n}: OK")

    total = len(CASES) + 2
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
