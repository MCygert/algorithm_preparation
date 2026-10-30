"""
LC 643 — Maximum Average Subarray I — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie pokazowe wzorca 3 (sliding window).

Cel każdego przypadku:
- test_1: [-1, -2, -3, -4], k=2 — same ujemne; łapie start maksimum od 0.
- test_2: [4, 0, 4, 3, 3], k=5 — k == len(nums), jedno okno; łapie pętlę przesuwania,
  która nie uwzględnia pierwszego okna albo wychodzi poza zakres.
- test_3: [0, 0, 0, 1, 9], k=2 — najlepsze okno na samym końcu; łapie off-by-one
  w zakresie pętli (ostatnie okno pominięte).
- test_4: [9, 1, 0, 0, 0], k=2 — najlepsze okno na samym początku; łapie porównywanie
  dopiero od drugiego okna.
- test_5: [1, 2], k=2 — średnia niecałkowita; łapie dzielenie całkowite `//`.
- test_6: [-5, 3, -2], k=1 — okno jednoelementowe z ujemnymi dookoła.
- test_7 (perf): n = 10^5, k = 5 * 10^4 — liczenie sumy każdego okna od zera
  to O(n · k) ≈ 2.5 · 10^9 operacji.
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "maximum_average_subarray_i.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([-1, -2, -3, -4], 2), -1.5),
    (([4, 0, 4, 3, 3], 5), 2.8),
    (([0, 0, 0, 1, 9], 2), 5.0),
    (([9, 1, 0, 0, 0], 2), 5.0),
    (([1, 2], 2), 1.5),
    (([-5, 3, -2], 1), 3.0),
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def _close(got, expected):
    return got is not None and abs(got - expected) < 1e-5


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.findMaxAverage(list(args[0]), args[1])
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
        if _close(got, expected):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy
    t = len(CASES) + 1
    random.seed(42)
    n, k = 100_000, 50_000
    nums = [random.randint(-10**4, 10**4) for _ in range(n)]
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    expected = max(prefix[i + k] - prefix[i] for i in range(n - k + 1)) / k

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.findMaxAverage(list(nums), k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n · k)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if not _close(got, expected):
            print(f"test_{t}: FAIL  zły wynik (got={got}, expected={expected})")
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
