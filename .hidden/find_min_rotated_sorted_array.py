"""
LC 153 — Find Minimum in Rotated Sorted Array — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-24: zadanie celowane, wzorzec 5 (binary search). Cele z sekcji 7
(aktywne, ≥ 3 razy):
- wskaźnik przesuwany zawsze / nigdy bez rozróżnienia (4×) — `mid` może
  być minimum, więc po jednej stronie trzeba zostawić `mid` w przedziale
  (`right = mid`), a po drugiej go odrzucić (`left = mid + 1`); `mid - 1`
  po obu stronach gubi odpowiedź, `left = mid` daje pętlę nieskończoną;
- źle zrozumiana treść (4×) — treść wymaga O(log n), więc `min(nums)`
  albo szukanie spadku liniowo nie wystarczy.

Cel każdego przypadku:
- test_1: [2, 1] — dwa elementy, minimum na końcu; łapie `left = mid`
  przy `left < right` (TIMEOUT) i porównanie z `nums[left]` zamiast
  `nums[right]`.
- test_2: [1, 2] — dwa elementy, bez obrotu; łapie `right = mid - 1`
  przy `nums[mid] < nums[right]` (mid = minimum odrzucone).
- test_3: [5, 1, 2, 3, 4] — minimum tuż za pierwszym elementem; łapie
  porównanie z `nums[0]` / `nums[left]`, które wybiera złą połowę.
- test_4: [2, 3, 4, 5, 1] — minimum na ostatnim miejscu; łapie górną
  granicę `len(nums) - 2` i pominięcie ostatniego indeksu.
- test_5: [1, 2, 3, 4, 5, 6, 7] — bez obrotu, dłuższa; łapie założenie,
  że tablica na pewno jest obrócona (szukanie „spadku” zwraca zły indeks
  albo `nums[-1]`).
- test_6: [3, 1, 2] — trzy elementy, minimum w środku; łapie `mid - 1`
  po trafieniu w minimum.
- test_7 (perf): tablica 5·10^5 elementów, 20 obrotów × 50 wywołań;
  `min(nums)` / liniowe szukanie spadku to O(n) na wywołanie.
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "find_min_rotated_sorted_array.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([2, 1],), 1),
    (([1, 2],), 1),
    (([5, 1, 2, 3, 4],), 1),
    (([2, 3, 4, 5, 1],), 1),
    (([1, 2, 3, 4, 5, 6, 7],), 1),
    (([3, 1, 2],), 1),
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.findMin(*args)
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s) — pętla się nie kończy  args={args!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}")
            failed += 1
            continue
        finally:
            signal.alarm(0)
        if got == expected:
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy: 20 obrotów tej samej posortowanej tablicy 5·10^5
    # (różne wartości, minimum = 0), każdy wywołany 50 razy; obroty
    # przygotowane przed pomiarem
    t = len(CASES) + 1
    n = 5 * 10**5
    base = list(range(0, 2 * n, 2))
    rng = random.Random(153)
    arrays = []
    for _ in range(20):
        r = rng.randrange(n)
        arrays.append(base[r:] + base[:r])
    arrays = arrays * 50
    signal.alarm(30)
    start = time.perf_counter()
    try:
        got = [s.findMin(a) for a in arrays]
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>30s) — prawdopodobnie O(n) na wywołanie albo pętla się nie kończy")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        bad = [g for g in got if g != 0]
        if bad:
            print(f"test_{t}: FAIL  zły wynik w {len(bad)} wywołaniach (np. got={bad[0]!r}, expected=0)")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n) na wywołanie")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
