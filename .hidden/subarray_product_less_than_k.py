"""
LC 713 — Subarray Product Less Than K — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-25: nowe zadanie (powtórka nr 2 dla LC 209), wzorzec 3 (sliding window).

Cel każdego przypadku:
- test_1: [1, 1, 1], k=1 — iloczyn 1 nigdy nie jest < 1; łapie skracanie
  okna bez warunku `left <= right` (left wyprzedza right, dzielenie przez
  element spoza okna / ujemna długość dodana do wyniku).
- test_2: [1, 2, 3], k=1 — to samo przy różnych wartościach; łapie wynik
  `right - left + 1` liczony, gdy okno jest puste (ujemny wkład).
- test_3: [10, 9, 10, 4, 3, 8, 3, 3, 6, 2, 10, 10, 9, 3], k=19 — wiele
  skróceń o kilka elementów naraz; łapie `if` zamiast `while` przy
  skracaniu (okno z iloczynem ≥ k liczone).
- test_4: [100, 1, 1, 1], k=100 — pierwszy element sam za duży; łapie
  zliczanie tylko okien zaczynających się od `left = 0`.
- test_5: [3, 1, 1, 1, 1, 3], k=4 — liczba podtablic, a nie najdłuższe
  okno; łapie `max` zamiast sumy i liczenie każdego okna tylko raz.
- test_6 (perf): n = 3·10^4, same jedynki, k = 2 → n(n+1)/2 podtablic;
  sprawdzanie każdego startu (nawet z przerwaniem) to O(n²).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "subarray_product_less_than_k.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


def brute(nums, k):
    count = 0
    for i in range(len(nums)):
        p = 1
        for j in range(i, len(nums)):
            p *= nums[j]
            if p >= k:
                break
            count += 1
    return count


CASES = [
    (([1, 1, 1], 1), 0),
    (([1, 2, 3], 1), 0),
    (([10, 9, 10, 4, 3, 8, 3, 3, 6, 2, 10, 10, 9, 3], 19), 18),
    (([100, 1, 1, 1], 100), 6),
    (([3, 1, 1, 1, 1, 3], 4), 20),
]
for (a, k), e in CASES:
    assert brute(a, k) == e, (a, k, e, brute(a, k))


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
            got = s.numSubarrayProductLessThanK(*args)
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

    t = len(CASES) + 1
    n = 3 * 10**4
    nums, k = [1] * n, 2
    expected = n * (n + 1) // 2

    signal.alarm(30)
    start = time.perf_counter()
    try:
        got = s.numSubarrayProductLessThanK(nums, k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>30s) — prawdopodobnie O(n²)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n²)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
