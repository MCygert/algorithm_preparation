"""
LC 1679 — Max Number of K-Sum Pairs — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [3, 3, 3], k=6 — ten sam element nie może być użyty jako własna para;
  nieparzysta liczba połówek k.
- test_2: [1, 1, 1, 1, 4, 4], k=5 — więcej jedynek niż czwórek; łapie
  liczenie par jako count(a) * count(b) albo nieusuwanie użytych elementów.
- test_3: [2, 3, 2, 3, 2, 3], k=5 — nieposortowane duplikaty, wszystkie się parują.
- test_4: [1, 2, 3, 4, 5, 6, 7], k=100 — brak jakiejkolwiek pary.
- test_5: [1, 5, 1, 5, 1], k=6 — para policzona dwa razy (raz od a, raz od b).
- test_6: [4, 4, 1, 3, 1, 3, 2, 2, 5, 5, 1, 5, 2, 1, 2, 3, 5, 4], k=2 —
  tylko pary (1, 1); dużo „szumu”.
- test_7 (perf): n = 10^5 — szukanie partnera pętlą w pętli albo
  `nums.remove(x)` w pętli to O(n^2).
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "max_k_sum_pairs.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([3, 3, 3], 6), 1),
    (([1, 1, 1, 1, 4, 4], 5), 2),
    (([2, 3, 2, 3, 2, 3], 5), 3),
    (([1, 2, 3, 4, 5, 6, 7], 100), 0),
    (([1, 5, 1, 5, 1], 6), 2),
    (([4, 4, 1, 3, 1, 3, 2, 2, 5, 5, 1, 5, 2, 1, 2, 3, 5, 4], 2), 2),
]


def reference(nums, k):
    nums = sorted(nums)
    left, right, ops = 0, len(nums) - 1, 0
    while left < right:
        total = nums[left] + nums[right]
        if total == k:
            ops += 1
            left += 1
            right -= 1
        elif total < k:
            left += 1
        else:
            right -= 1
    return ops


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        try:
            got = s.maxOperations(list(args[0]), args[1])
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
    n, k = 100_000, 1_000
    nums = [random.randint(1, k) for _ in range(n)]
    expected = reference(nums, k)
    start = time.perf_counter()
    try:
        got = s.maxOperations(list(nums), k)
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
