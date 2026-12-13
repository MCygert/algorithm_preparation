"""
LC 153 — Find Minimum in Rotated Sorted Array — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-24: zadanie celowane, wzorzec 5 (binary search). Cele (sekcja 7):
- źle zrozumiana treść — wymaganie O(log n) w ostatnim zdaniu treści
  (to samo, co pominięte w LC 34);
- wskaźnik przesuwany zawsze / nigdy — w każdej gałęzi trzeba zdecydować,
  czy `mid` może być odpowiedzią (`right = mid`) czy nie (`left = mid + 1`).

Cel każdego przypadku:
- test_1: [1, 2] — bez rotacji, dwa elementy; łapie `right = mid - 1`
  (wyrzuca minimum) i pętlę nieskończoną przy `left = mid`.
- test_2: [2, 3, 4, 5, 1] — minimum na ostatnim indeksie; łapie `right` jako
  pozycję za końcem / odczyt `nums[right]` poza tablicą.
- test_3: [1, 2, 3, 4, 5] — bez rotacji; łapie porównanie `mid` z lewym
  końcem, które przy braku rotacji idzie w złą stronę.
- test_4: [5, 1, 2, 3, 4] — minimum na indeksie 1, tuż za skokiem.
- test_5: [3, 1, 2] — minimum w środku, trzy elementy.
- test_6: wszystkie rotacje [0..n-1] dla n = 1..40 oraz losowe wartości
  (unikalne, także ujemne).
- test_7 (złożoność): n = 10^6, 30 rotacji; liczba odczytów elementów
  (indeks, iteracja, wycinek) ≤ 4·⌈log2 n⌉ + 10 na wywołanie — `min(nums)`,
  pętla liniowa i wycinki odpadają, nawet jeśli mieszczą się w czasie.
"""
import importlib.util
import math
import os
import random
import signal
import sys
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    _here, "..", "code", "find_minimum_rotated_sorted_array.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class CountingList(list):
    """Lista liczącą każdy odczyt elementu."""

    def __init__(self, *a):
        super().__init__(*a)
        self.reads = 0

    def __getitem__(self, idx):
        if isinstance(idx, slice):
            self.reads += len(range(*idx.indices(len(self))))
        else:
            self.reads += 1
        return super().__getitem__(idx)

    def __iter__(self):
        self.reads += len(self)
        return super().__iter__()

    def __reversed__(self):
        self.reads += len(self)
        return super().__reversed__()

    def __contains__(self, x):
        self.reads += len(self)
        return super().__contains__(x)

    def copy(self):
        self.reads += len(self)
        return super().copy()

    def index(self, *a):
        self.reads += len(self)
        return super().index(*a)


CASES = [
    (([1, 2],), 1),
    (([2, 3, 4, 5, 1],), 1),
    (([1, 2, 3, 4, 5],), 1),
    (([5, 1, 2, 3, 4],), 1),
    (([3, 1, 2],), 1),
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def _check(s, i, nums, expected, limit=2):
    signal.alarm(limit)
    try:
        got = s.findMin(list(nums))
    except _Timeout:
        print(f"test_{i}: FAIL  TIMEOUT (>{limit}s) — pętla się nie kończy  nums={nums!r}")
        return False
    except Exception as e:
        print(f"test_{i}: ERROR  {type(e).__name__}: {e}  nums={nums!r}")
        return False
    finally:
        signal.alarm(0)
    if got != expected:
        print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  nums={nums!r}")
        return False
    return True


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, ((nums,), expected) in enumerate(CASES, 1):
        if _check(s, i, nums, expected):
            print(f"test_{i}: OK")
        else:
            failed += 1

    t = len(CASES) + 1
    rng = random.Random(153)
    ok = True
    for n in range(1, 41):
        base = list(range(n))
        for r in range(n):
            if not _check(s, t, base[r:] + base[:r], 0):
                ok = False
                break
        if not ok:
            break
    if ok:
        for _ in range(500):
            n = rng.randint(1, 30)
            vals = sorted(rng.sample(range(-5000, 5001), n))
            r = rng.randrange(n)
            if not _check(s, t, vals[r:] + vals[:r], vals[0]):
                ok = False
                break
    if ok:
        print(f"test_{t}: OK  (wszystkie rotacje n ≤ 40 + 500 losowych)")
    else:
        failed += 1

    t += 1
    n = 10**6
    base = list(range(-n // 2, n - n // 2))
    limit_reads = 4 * math.ceil(math.log2(n)) + 10
    rotations = [0, 1, n - 1, n // 2] + [rng.randrange(n) for _ in range(26)]
    worst = 0
    ok = True
    signal.alarm(30)
    start = time.perf_counter()
    try:
        for r in rotations:
            arr = CountingList(base[r:] + base[:r])
            got = s.findMin(arr)
            worst = max(worst, arr.reads)
            if got != base[0]:
                print(f"test_{t}: FAIL  zły wynik  got={got!r}  expected={base[0]!r}  rotacja={r}")
                ok = False
                break
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>30s)")
        ok = False
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        ok = False
    finally:
        signal.alarm(0)
    elapsed = time.perf_counter() - start
    if ok and worst > limit_reads:
        print(f"test_{t}: FAIL  poprawny wynik, ale {worst} odczytów elementów na wywołanie "
              f"(limit {limit_reads} dla n = 10^6) — rozwiązanie nie jest O(log n)")
        ok = False
    if ok:
        print(f"test_{t}: OK  (max {worst} odczytów / wywołanie, {elapsed:.3f}s łącznie)")
    else:
        failed += 1

    total = t
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
