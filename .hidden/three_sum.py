"""
LC 15 — 3Sum — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: same zera, więcej niż 3 — łapie rozwiązania, które zwracają
  [0, 0, 0] wielokrotnie (brak deduplikacji trójek).
- test_2: powtórzenia zarówno elementu "pierwszego", jak i par — łapie
  deduplikację tylko na jednym z poziomów (np. pomijanie duplikatów
  pierwszego elementu, ale nie środkowego/ostatniego).
- test_3: dłuższe wejście z wieloma trójkami — łapie przerwanie pętli
  wewnętrznej po pierwszym trafieniu (trzeba szukać dalej).
- test_4: wejście nieposortowane, kilka trójek z tym samym pierwszym
  elementem — łapie rozwiązania, które zakładają posortowany input.
- test_5: duplikaty, które mogą dać tę samą trójkę z różnych indeksów —
  łapie deduplikację po indeksach zamiast po wartościach.
- test_6 (perf): n = 3000 losowych liczb z [-10^5, 10^5] (górna granica
  z ograniczeń LC) — O(n^3) nie przechodzi, O(n^2) przechodzi.
  Odpowiednik TLE na LeetCode.
"""
import random
import time
from typing import List

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "three_sum.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


def _reference(nums: List[int]) -> List[List[int]]:
    # referencyjne O(n^2), używane tylko do generowania expected
    # dla testu wydajnościowego z losowym wejściem
    nums = sorted(nums)
    n = len(nums)
    out = []
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        lo, hi = i + 1, n - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if s < 0:
                lo += 1
            elif s > 0:
                hi -= 1
            else:
                out.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
                hi -= 1
    return out


def normalize(triplets):
    return sorted(sorted(t) for t in triplets)


CASES = [
    # (args, expected)
    (([0, 0, 0, 0],), [[0, 0, 0]]),
    (([-2, 0, 0, 2, 2],), [[-2, 0, 2]]),
    (([-1, 0, 1, 2, -1, -4, -2, -3, 3, 0, 4],),
     [[-4, 0, 4], [-4, 1, 3], [-3, -1, 4], [-3, 0, 3], [-3, 1, 2],
      [-2, -1, 3], [-2, 0, 2], [-1, -1, 2], [-1, 0, 1]]),
    (([3, 0, -2, -1, 1, 2],), [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]),
    (([1, -1, -1, 0],), [[-1, 0, 1]]),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.threeSum(*args)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        try:
            ok = normalize(got) == normalize(expected)
        except TypeError:
            ok = False
        if ok:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    n = len(CASES) + 1
    random.seed(42)
    big = [random.randint(-100_000, 100_000) for _ in range(3000)]
    expected = normalize(_reference(big))
    start = time.perf_counter()
    try:
        got = s.threeSum(list(big))
    except Exception as e:
        print(f"test_{n}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        try:
            ok = normalize(got) == expected
        except TypeError:
            ok = False
        if not ok:
            print(f"test_{n}: FAIL  zły wynik (got={type(got).__name__}, expected {len(expected)} trójek)")
            failed += 1
        elif elapsed > 3.0:
            print(f"test_{n}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 3.0s) — prawdopodobnie O(n^3)")
            failed += 1
        else:
            print(f"test_{n}: OK  ({elapsed:.3f}s)")

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
