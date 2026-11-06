"""
LC 904 — Fruit Into Baskets — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Mock interview 2026-11-06, wzorzec 3 (sliding window).

Cel każdego przypadku:
- test_1: najlepszy fragment w środku, trzy rodzaje po obu stronach — łapie liczenie tylko od początku.
- test_2: rodzaje przeplatane (1,4,1,4) — łapie przesuwanie lewego końca do ostatniej zmiany rodzaju
  zamiast do miejsca, gdzie znika jeden z dwóch rodzajów.
- test_3: najlepszy fragment na samym końcu — łapie brak aktualizacji wyniku po wyjściu z pętli.
- test_4: dwa elementy, dwa rodzaje — łapie off-by-one w długości okna.
- test_5: przy wejściu trzeciego rodzaju zostaje ostatni blok poprzedniego, a nie cały — łapie
  kasowanie okna w całości.
- test_6: długi blok w środku po wielu zmianach — łapie nieaktualny licznik po usunięciu rodzaju.
- test_7 (perf): n = 10^5 — liczenie każdego okna od zera / start z każdego indeksu to O(n²).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "fruit_into_baskets.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution

CASES = [
    (([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4],), 5),
    (([1, 0, 1, 4, 1, 4, 1, 2, 3],), 5),
    (([0, 1, 6, 6, 4, 4, 6],), 5),
    (([1, 2],), 2),
    (([1, 2, 1, 2, 3],), 4),
    (([1, 2, 3, 2, 2, 3, 3, 3, 1],), 7),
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
            got = s.totalFruit(list(args[0]))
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
    fruits = [random.randint(0, 2) for _ in range(n)]
    fruits[30_000:60_000] = [random.randint(5, 6) for _ in range(30_000)]
    best, left, count = 0, 0, {}
    for right, f in enumerate(fruits):
        count[f] = count.get(f, 0) + 1
        while len(count) > 2:
            count[fruits[left]] -= 1
            if count[fruits[left]] == 0:
                del count[fruits[left]]
            left += 1
        best = max(best, right - left + 1)
    expected = best

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.totalFruit(list(fruits))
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
