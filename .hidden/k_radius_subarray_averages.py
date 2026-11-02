"""
LC 2090 — K Radius Subarray Averages — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane 2026-11-02, wzorzec 3 (sliding window), cel: ujemny indeks.

Cel każdego przypadku:
- test_1: k = 0 — okno jednoelementowe, średnia równa elementowi; łapie złe wyliczenie rozmiaru okna.
- test_2: 2k + 1 == n — dokładnie jedno okno; łapie off-by-one w warunku „okno się mieści”.
- test_3: 2k + 1 == n + 1 — okno o jeden za duże; łapie cichy odczyt spoza zakresu lub `IndexError`.
- test_4: dzielenie z odcięciem — łapie `round()` i wynik typu float.
- test_5: duża wartość na początku — łapie ujemny indeks (`nums[i - k]` przy `i < k` czyta koniec tablicy).
- test_6: duża wartość na końcu — łapie pominięcie ostatniego okna.
- test_7 (perf): n = 2 * 10^5, k = 5 * 10^4 — liczenie każdego okna od zera to O(n · k).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "k_radius_subarray_averages.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 3], 0), [1, 2, 3]),
    (([1, 2, 3, 4, 5], 2), [-1, -1, 3, -1, -1]),
    (([1, 2, 3, 4], 2), [-1, -1, -1, -1]),
    (([1, 2, 2], 1), [-1, 1, -1]),
    (([9, 0, 0, 0, 0], 1), [-1, 3, 0, 0, -1]),
    (([0, 0, 0, 0, 9], 1), [-1, 0, 0, 3, -1]),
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
            got = s.getAverages(list(args[0]), args[1])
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
        if got == expected and all(type(x) is int for x in got):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n, k = 200_000, 50_000
    nums = [random.randint(0, 10**5) for _ in range(n)]
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    size = 2 * k + 1
    expected = [-1] * n
    for c in range(k, n - k):
        expected[c] = (prefix[c + k + 1] - prefix[c - k]) // size

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.getAverages(list(nums), k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n · k)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n · k)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
