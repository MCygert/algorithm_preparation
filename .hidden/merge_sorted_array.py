"""
LC 88 — Merge Sorted Array — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [4, 5, 6, 0, 0, 0] + [1, 2, 3] — cały nums2 mniejszy; łapie
  rozwiązania, które kończą pętlę, gdy wyczerpie się nums1, i nie
  przepisują reszty nums2.
- test_2: [1, 2, 3, 0, 0, 0] + [4, 5, 6] — cały nums2 większy; łapie
  nadpisanie elementów nums1, których jeszcze nie przeczytano.
- test_3: [0, 0, 0, 0, 0] (m=0) + [1, 2, 3, 4, 5] — nums1 bez danych;
  łapie dostęp do nums1[m - 1] przy m = 0 (ujemny indeks czyta ostatni).
- test_4: [-5, -1, 0, 3, 0, 0, 0] + [-3, 0, 7] — ujemne i duplikaty
  między tablicami; łapie wartości-wartowniki i źle rozstrzygnięte remisy.
- test_5: [1, 3, 5, 7, 0, 0, 0, 0] + [2, 4, 6, 8] — przeplatane; łapie
  off-by-one przy pozycji zapisu.
- test_6 (perf): m = n = 100_000 — wstawianie w środek listy
  (insert/pop) w pętli to O((m+n)^2) i nie zmieści się w limicie.
- test_7 (reguła z treści): wynik w tej samej liście nums1 — kod nie może
  przypisywać nowej listy do nums1.
"""
import random
import re
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "merge_sorted_array.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3), [1, 2, 3, 4, 5, 6]),
    (([1, 2, 3, 0, 0, 0], 3, [4, 5, 6], 3), [1, 2, 3, 4, 5, 6]),
    (([0, 0, 0, 0, 0], 0, [1, 2, 3, 4, 5], 5), [1, 2, 3, 4, 5]),
    (([-5, -1, 0, 3, 0, 0, 0], 4, [-3, 0, 7], 3), [-5, -3, -1, 0, 0, 3, 7]),
    (([1, 3, 5, 7, 0, 0, 0, 0], 4, [2, 4, 6, 8], 4), [1, 2, 3, 4, 5, 6, 7, 8]),
]


def check(s, i, nums1, m, nums2, n, expected):
    try:
        s.merge(nums1, m, nums2, n)
    except Exception as e:
        print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
        return False
    if nums1 == expected:
        return True
    if len(expected) > 20:
        bad = next((j for j, (a, b) in enumerate(zip(nums1, expected)) if a != b), None)
        print(f"test_{i}: FAIL  len={len(nums1)} (expected {len(expected)}), pierwsza różnica na indeksie {bad}")
    else:
        print(f"test_{i}: FAIL  got nums1={nums1!r}  expected={expected!r}")
    return False


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        nums1, m, nums2, n = list(args[0]), args[1], list(args[2]), args[3]
        if check(s, i, nums1, m, nums2, n, expected):
            print(f"test_{i}: OK")
        else:
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    size = 100_000
    a = sorted(random.randint(-10**9, 10**9) for _ in range(size))
    b = sorted(random.randint(-10**9, 10**9) for _ in range(size))
    expected = sorted(a + b)
    nums1 = a + [0] * size
    start = time.perf_counter()
    ok = check(s, t, nums1, size, b, size, expected)
    elapsed = time.perf_counter() - start
    if not ok:
        failed += 1
    elif elapsed > 1.0:
        print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n^2)")
        failed += 1
    else:
        print(f"test_{t}: OK  ({elapsed:.3f}s)")

    # in-place: kod nie może przypisywać nowej listy do nums1
    t += 1
    with open(_target, encoding="utf-8") as f:
        source = f.read().split("CASES = [")[0]
    if re.search(r"\bnums1\s*=(?!=)", source):
        print(f"test_{t}: FAIL  `nums1 = ...` tworzy nową listę — wynik musi być w oryginalnej (in-place)")
        failed += 1
    else:
        print(f"test_{t}: OK")

    total = len(CASES) + 2
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
