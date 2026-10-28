"""
LC 350 — Intersection of Two Arrays II — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane (krok 2): „Usuwanie/wstawianie w środku listy w pętli → O(n^2)”.

Cel każdego przypadku:
- test_1: [1, 2, 2, 1] i [2] — liczność to minimum z obu stron, nie z nums1.
- test_2: [2] i [1, 2, 2, 1] — to samo w drugą stronę (krótsza tablica pierwsza).
- test_3: [1, 1, 1, 2] i [1, 1] — łapie użycie zbioru (zwraca [1] zamiast [1, 1]).
- test_4: [1, 2, 3] i [4, 5, 6] — brak części wspólnej.
- test_5: [0, 0, 5] i [5, 0, 0, 0] — wartość 0; łapie sprawdzanie `if counts.get(x)`
  pomylone z „klucz istnieje” przy liczniku spadającym do 0.
- test_6: [7, 7, 8, 8] i [8, 7, 8, 7, 7] — duplikaty obu wartości przemieszane.
- test_7 (perf): n = 2 * 10^5 w obu tablicach — `x in lista` / `lista.remove(x)`
  w pętli to O(n^2). (Większe niż ograniczenia LC — odpowiednik follow-upu.)
"""
import random
import time
from collections import Counter

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "intersection_of_two_arrays_ii.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 2, 1], [2]), [2]),
    (([2], [1, 2, 2, 1]), [2]),
    (([1, 1, 1, 2], [1, 1]), [1, 1]),
    (([1, 2, 3], [4, 5, 6]), []),
    (([0, 0, 5], [5, 0, 0, 0]), [0, 0, 5]),
    (([7, 7, 8, 8], [8, 7, 8, 7, 7]), [7, 7, 8, 8]),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.intersect(list(args[0]), list(args[1]))
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got is not None and sorted(got) == sorted(expected):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n = 200_000
    a = [random.randint(0, 10**6) for _ in range(n)]
    b = [random.randint(0, 10**6) for _ in range(n)]
    expected = sorted((Counter(a) & Counter(b)).elements())
    start = time.perf_counter()
    try:
        got = s.intersect(list(a), list(b))
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got is None or sorted(got) != expected:
            print(f"test_{t}: FAIL  zły wynik (len got={None if got is None else len(got)}, expected={len(expected)})")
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
