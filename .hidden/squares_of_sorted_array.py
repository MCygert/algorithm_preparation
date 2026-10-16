"""
LC 977 — Squares of a Sorted Array — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [-5, -3, -1] — same ujemne; łapie rozwiązania, które zakładają,
  że największy kwadrat jest zawsze z prawej, i pomijanie indeksu 0.
- test_2: [1, 2, 3] — same dodatnie; łapie odwrotne założenie.
- test_3: [-2, 1] — dwa elementy; łapie pętlę `while left < right`, która
  gubi ostatni element (gdy wskaźniki się spotkają).
- test_4: [-3, -3, 3, 3] — remisy |a| == |b|; łapie nieobsłużoną równość
  (żadna gałąź się nie wykonuje).
- test_5: [-10000, 0, 10000] — wartości graniczne z treści, zero w środku.
- test_6 (perf): n = 2·10^5 — wstawianie na początek listy (`insert(0, x)`)
  w pętli to O(n^2). (Sortowanie O(n log n) przejdzie — ocena w review.)
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "squares_of_sorted_array.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([-5, -3, -1],), [1, 9, 25]),
    (([1, 2, 3],), [1, 4, 9]),
    (([-2, 1],), [1, 4]),
    (([-3, -3, 3, 3],), [9, 9, 9, 9]),
    (([-10000, 0, 10000],), [0, 100000000, 100000000]),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.sortedSquares(list(args[0]))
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
    t = len(CASES) + 1
    random.seed(42)
    n = 200_000
    nums = sorted(random.randint(-10_000, 10_000) for _ in range(n))
    expected = sorted(x * x for x in nums)
    start = time.perf_counter()
    try:
        got = s.sortedSquares(list(nums))
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            bad = next((j for j, (a, b) in enumerate(zip(got, expected)) if a != b), None) if isinstance(got, list) else None
            print(f"test_{t}: FAIL  zły wynik (len={len(got) if isinstance(got, list) else '?'}, pierwsza różnica na indeksie {bad})")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
