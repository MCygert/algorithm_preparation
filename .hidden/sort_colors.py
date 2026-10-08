"""
LC 75 — Sort Colors — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 2, 0] — po zamianie z prawym końcem na bieżącą pozycję trafia
  element, który trzeba jeszcze obejrzeć; łapie przesuwanie bieżącego
  wskaźnika zawsze, niezależnie od tego, z której strony przyszła zamiana.
- test_2: [2, 2, 0, 0] — same skrajne kolory, brak środkowego; łapie błędy
  przy kolejnych zamianach z obu końców.
- test_3: [0, 0, 1] / już posortowane — łapie zbędne zamiany, które psują
  poprawną kolejność, i złe warunki stopu.
- test_4: [2, 0] — dwa elementy, odwrotna kolejność; łapie off-by-one
  w warunku pętli (`<` vs `<=`).
- test_5: dłuższa mieszanka z powtórzeniami.
- test_6 (perf): n = 1_000_000 losowych 0/1/2 — rozwiązanie kwadratowe
  (np. bubble/insertion sort) nie zmieści się w limicie; liniowe przechodzi.
- test_7 (reguła z treści): kod nie może używać `sort(` ani `sorted(`.
"""
import random
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "sort_colors.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    # (args, expected)
    (([1, 2, 0],), [0, 1, 2]),
    (([2, 2, 0, 0],), [0, 0, 2, 2]),
    (([0, 0, 1],), [0, 0, 1]),
    (([2, 0],), [0, 2]),
    (([1, 0, 2, 1, 0, 2, 1, 0, 2, 2, 0, 1],), [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2]),
]


def run():
    s, failed = Solution(), 0

    for i, (args, expected) in enumerate(CASES, 1):
        nums = list(args[0])
        try:
            s.sortColors(nums)
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        if nums == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={nums!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    n = len(CASES) + 1
    random.seed(42)
    big = [random.randint(0, 2) for _ in range(1_000_000)]
    expected = [0] * big.count(0) + [1] * big.count(1) + [2] * big.count(2)
    start = time.perf_counter()
    try:
        s.sortColors(big)
    except Exception as e:
        print(f"test_{n}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if big != expected:
            print(f"test_{n}: FAIL  zły wynik")
            failed += 1
        elif elapsed > 3.0:
            print(f"test_{n}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 3.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{n}: OK  ({elapsed:.3f}s)")

    # reguła z treści: bez bibliotecznego sortowania
    n += 1
    with open(_target, encoding="utf-8") as f:
        source = f.read().split("CASES = [")[0]
    if "sort(" in source.replace("sortColors(", "") or "sorted(" in source:
        print(f"test_{n}: FAIL  użyto bibliotecznego sortowania (zakazane w treści zadania)")
        failed += 1
    else:
        print(f"test_{n}: OK")

    total = len(CASES) + 2
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
