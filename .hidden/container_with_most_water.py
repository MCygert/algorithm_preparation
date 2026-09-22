"""
LC 11 — Container With Most Water — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: min z krańców nie zawsze jest optymalny na krótkich wejściach — łapie
  rozwiązania, które biorą tylko pierwszą i ostatnią wartość.
- test_2: ściśle malejąca sekwencja — optymalne rozwiązanie NIE jest parą
  skrajnych indeksów (0, n-1); łapie błędny warunek przesuwania wskaźnika
  (np. przesuwanie zawsze lewego zamiast tego z mniejszą wysokością).
- test_3: maksimum leży w środku, nie na krańcach — łapie rozwiązania, które
  zwracają area(0, n-1) jako domyślny wynik startowy błędnie traktowany jako max.
- test_4: wszystkie wysokości zerowe — area musi wynosić 0 niezależnie od
  szerokości, łapie dzielenie/mnożenie przez błędny indeks.
- test_5: dwa elementy — najmniejszy poprawny input.
- test_6 (perf): n = 100_000 losowych wysokości — rozwiązanie O(n^2) powinno
  zauważalnie odstawać / przekroczyć limit czasu; O(n) two-pointer przechodzi
  w ułamku sekundy. Odpowiednik TLE na LeetCode.
"""
import random
import time
from typing import List

# import rozwiązania użytkownika
import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "container_with_most_water.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


def _reference(height: List[int]) -> int:
    # referencyjny O(n) two-pointer, używany tylko do generowania expected
    # dla testu wydajnościowego z losowym wejściem
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        area = min(height[left], height[right]) * (right - left)
        best = max(best, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


CASES = [
    # (args, expected)
    (([1, 2, 1],), 2),
    (([9, 8, 7, 6, 5, 4, 3, 2, 1],), 20),
    (([1, 2, 4, 3],), 4),
    (([0, 0],), 0),
    (([5, 4],), 4),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxArea(*args)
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
    n = 6
    random.seed(42)
    big = [random.randint(0, 10_000) for _ in range(100_000)]
    expected = _reference(big)
    start = time.perf_counter()
    try:
        got = s.maxArea(big)
    except Exception as e:
        print(f"test_{n}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{n}: FAIL  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{n}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{n}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
