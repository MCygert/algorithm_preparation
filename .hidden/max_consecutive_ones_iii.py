"""
LC 1004 — Max Consecutive Ones III — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-24: nowe zadanie (powtórka nr 2 dla LC 1493), wzorzec 3 (sliding window).

Cel każdego przypadku:
- test_1: [1, 0, 1, 1], k=0 — zero niedozwolone; łapie okno, które zawsze
  dopuszcza jedno zero (przeniesione z LC 1493).
- test_2: [0, 0, 0], k=5 — k większe niż liczba zer; łapie wynik większy
  niż długość tablicy albo `left` wychodzący poza tablicę.
- test_3: [0, 1, 1, 0, 1, 0, 1, 1, 1], k=1 — najlepsze okno na końcu; łapie
  wynik aktualizowany tylko przy skracaniu okna (stan po pętli).
- test_4: [1, 1, 1, 0, 1, 0, 0, 1], k=1 — najlepsze okno na początku, potem
  krótsze; łapie wynik nadpisywany ostatnim oknem zamiast `max`.
- test_5: [0, 1, 0, 1, 0, 1, 1, 0, 1], k=2 — po przekroczeniu `left` musi
  przeskoczyć dokładnie za najstarsze zero w oknie; łapie `left = right`,
  `left += 1` bez sprawdzenia, co wypada, i liczenie zer okna od zera.
- test_6 (perf): n = 10^5, k = 5·10^3, losowe zera; przeliczanie okna od
  zera albo sprawdzanie każdego startu to O(n · k) / O(n²).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "max_consecutive_ones_iii.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


def reference(nums, k):
    best = left = zeros = 0
    for right, x in enumerate(nums):
        zeros += x == 0
        while zeros > k:
            zeros -= nums[left] == 0
            left += 1
        best = max(best, right - left + 1)
    return best


CASES = [
    (([1, 0, 1, 1], 0), 2),
    (([0, 0, 0], 5), 3),
    (([0, 1, 1, 0, 1, 0, 1, 1, 1], 1), 5),
    (([1, 1, 1, 0, 1, 0, 0, 1], 1), 5),
    (([0, 1, 0, 1, 0, 1, 1, 0, 1], 2), 6),
]
for (a, k), e in CASES:
    assert reference(a, k) == e, (a, k, e, reference(a, k))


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
            got = s.longestOnes(*args)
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
    rng = random.Random(1004)
    nums = [0 if rng.random() < 0.3 else 1 for _ in range(10**5)]
    k = 5000
    expected = reference(nums, k)

    signal.alarm(20)
    start = time.perf_counter()
    try:
        got = s.longestOnes(nums, k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(n · k) albo O(n²)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 2.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
