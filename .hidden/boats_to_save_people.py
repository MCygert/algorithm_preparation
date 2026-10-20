"""
LC 881 — Boats to Save People — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 1, 2, 2], limit 3 — parowanie sąsiadów po sortowaniu
  ((1,1), (2), (2) = 3) zamiast lekki + ciężki ((1,2), (1,2) = 2).
- test_2: [1, 1, 1], limit 3 — łódź mieści najwyżej 2 osoby, nawet jeśli
  waga pozwala na więcej; łapie zachłanne pakowanie „ile się zmieści".
- test_3: [5, 1, 4, 2, 3], limit 6 — nieparzysta liczba osób, środkowa płynie
  sama; łapie `while left < right`, które gubi ostatnią osobę.
- test_4: [1, 5, 3, 3], limit 6 — obie pary sumują się dokładnie do limitu;
  łapie `<` zamiast `<=` przy porównaniu z limitem.
- test_5: [4, 4, 4, 4], limit 5 — nikt się nie paruje; łapie przesuwanie
  obu wskaźników zawsze.
- test_6 (perf): n = 5 * 10^4 — szukanie partnera pętlą w pętli to O(n^2)
  (~10^9 operacji) i nie zmieści się w limicie.
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "boats_to_save_people.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 1, 2, 2], 3), 2),
    (([1, 1, 1], 3), 2),
    (([5, 1, 4, 2, 3], 6), 3),
    (([1, 5, 3, 3], 6), 2),
    (([4, 4, 4, 4], 5), 4),
]


def reference(people, limit):
    people = sorted(people)
    left, right, boats = 0, len(people) - 1, 0
    while left <= right:
        if people[left] + people[right] <= limit:
            left += 1
        right -= 1
        boats += 1
    return boats


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.numRescueBoats(list(args[0]), args[1])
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
    n, limit = 50_000, 30_000
    people = [random.randint(1, limit) for _ in range(n)]
    expected = reference(people, limit)
    start = time.perf_counter()
    try:
        got = s.numRescueBoats(list(people), limit)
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
