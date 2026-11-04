"""
LC 209 — Minimum Size Subarray Sum — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane 2026-11-04 (ujemny indeks), wzorzec 3 (sliding window, okno zmiennej długości).

Cel każdego przypadku:
- test_1: odpowiedzią jest cała tablica — łapie off-by-one w długości i w górnej granicy.
- test_2: najlepsze okno na samym końcu — łapie pominięcie ostatniego elementu.
- test_3: najlepsze okno na samym początku — łapie porównywanie dopiero od drugiego okna.
- test_4: po jednym dużym elemencie trzeba wyrzucić kilka naraz — łapie `if` zamiast pętli.
- test_5: pierwsze zmniejszenie okna przy lewym końcu 0 — łapie odczyt `nums[left - 1]` = `nums[-1]`
  i wyrzucenie złego elementu (`left += 1` przed odczytem).
- test_6: suma całej tablicy mniejsza niż target — łapie zwrócenie wartości startowej zamiast 0.
- test_7: najkrótsze okno na początku, potem dłuższe okna też spełniają warunek — łapie
  nadpisanie wyniku ostatnim trafieniem zamiast zachowania najmniejszego (dodany 2026-11-04,
  bo testy 1–6 tego nie łapały).
- test_8 (perf): n = 10^5 — liczenie każdego okna od zera to O(n²).
"""
import bisect
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "min_size_subarray_sum.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    ((15, [1, 2, 3, 4, 5]), 5),
    ((7, [1, 1, 1, 1, 7]), 1),
    ((7, [7, 1, 1, 1, 1]), 1),
    ((100, [1, 1, 1, 1, 100]), 1),
    ((6, [1, 3, 3, 1, 1, 5]), 2),
    ((1000, [1, 2, 3]), 0),
    ((7, [7, 1, 1, 1, 1, 4, 3]), 1),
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
            got = s.minSubArrayLen(args[0], list(args[1]))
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

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n = 100_000
    nums = [random.randint(1, 10_000) for _ in range(n)]
    target = sum(nums) // 3
    prefix = [0]
    for num in nums:
        prefix.append(prefix[-1] + num)
    expected = 0
    for i in range(n):
        j = bisect.bisect_left(prefix, prefix[i] + target)
        if j <= n and (expected == 0 or j - i < expected):
            expected = j - i

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.minSubArrayLen(target, list(nums))
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n²)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik (got={got}, expected={expected})")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n²)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
