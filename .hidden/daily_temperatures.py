"""
LC 739 — Daily Temperatures — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-19: wzorzec 4 (stack), 5. zadanie.

Cel każdego przypadku:
- test_1: [90, 80, 70, 60] — malejąco, nic cieplejszego → same zera;
  łapie brak wypełnienia zerami dla dni bez odpowiedzi.
- test_2: [70, 70, 71] — równa temperatura nie jest cieplejsza → [2, 1, 0];
  łapie `>=` zamiast `>`.
- test_3: [80, 60, 70, 65, 90] — odpowiedź daleko, po kilku spadkach i
  wzrostach → [4, 1, 2, 1, 0]; łapie „najbliższy wyższy od sąsiada” zamiast
  pierwszego cieplejszego.
- test_4: [30, 100, 30, 100, 30] — przeplatane → [1, 0, 1, 0, 0]; łapie
  zgubienie dni oczekujących po obsłużeniu jednego.
- test_5: [75, 71, 69, 72, 76] — jeden dzień rozwiązuje kilka oczekujących
  naraz → [4, 2, 1, 1, 0]; łapie obsłużenie tylko jednego oczekującego.
- test_6: [55, 50, 45, 40, 60] — wszystkie oczekujące rozwiązane ostatnim
  dniem → [4, 3, 2, 1, 0]; łapie odczyt pustej struktury.
- test_7 (perf): 10^5 dni, [50] * (n - 1) + [51] — szukanie w przód od każdego
  dnia to O(n²).
"""
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "daily_temperatures.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([90, 80, 70, 60],), [0, 0, 0, 0]),
    (([70, 70, 71],), [2, 1, 0]),
    (([80, 60, 70, 65, 90],), [4, 1, 2, 1, 0]),
    (([30, 100, 30, 100, 30],), [1, 0, 1, 0, 0]),
    (([75, 71, 69, 72, 76],), [4, 2, 1, 1, 0]),
    (([55, 50, 45, 40, 60],), [4, 3, 2, 1, 0]),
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
            got = s.dailyTemperatures(*args)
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
    n = 100_000
    big = [50] * (n - 1) + [51]
    expected = [n - 1 - i for i in range(n - 1)] + [0]

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.dailyTemperatures(big)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^2)")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
