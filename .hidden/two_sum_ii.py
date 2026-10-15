"""
LC 167 — Two Sum II — HIDDEN TESTS (mock interview 2026-10-15)
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 4, 7, 10], 8 — 4 + 4 = 8 kusi; łapie użycie tego samego
  elementu dwa razy (zwrot [2, 2]).
- test_2: [1, 2, 3, 4, 5, 6, 7, 20], 21 — para na samych krańcach;
  łapie off-by-one przy pierwszym/ostatnim indeksie.
- test_3: [-5, -3, 0, 2, 7], -1 — liczby ujemne; łapie wartości-wartowniki
  i przerywanie przy „za dużej” sumie.
- test_4: [0, 0, 3, 4], 0 — zera i duplikaty obok siebie.
- test_5: [2, 5, 5, 11], 10 — ta sama wartość pod dwoma indeksami
  (poprawne [2, 3]); łapie zbyt agresywne pomijanie duplikatów.
- test_6 (perf): n = 10^5, para w środku tablicy — O(n^2) się nie zmieści.
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "two_sum_ii.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 4, 7, 10], 8), [1, 3]),
    (([1, 2, 3, 4, 5, 6, 7, 20], 21), [1, 8]),
    (([-5, -3, 0, 2, 7], -1), [2, 4]),
    (([0, 0, 3, 4], 0), [1, 2]),
    (([2, 5, 5, 11], 10), [2, 3]),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.twoSum(list(args[0]), args[1])
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy: same parzyste + jedna nieparzysta; target nieparzysty,
    # więc jedyna para to (nieparzysta, konkretna parzysta)
    t = len(CASES) + 1
    random.seed(42)
    n = 100_000
    evens = random.sample(range(-10**8, 10**8, 2), n - 1)
    odd = 70_000_001
    partner = evens[n // 3]
    numbers = sorted(evens + [odd])
    target = odd + partner
    expected = sorted([numbers.index(odd) + 1, numbers.index(partner) + 1])
    start = time.perf_counter()
    try:
        got = s.twoSum(numbers, target)
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  got={got!r}  expected={expected!r}")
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
