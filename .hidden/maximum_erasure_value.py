"""
LC 1695 — Maximum Erasure Value — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane 2026-11-05, wzorzec 3 (sliding window), okno zmiennej długości,
cel: stan okna liczony od zera w każdym kroku.

Cel każdego przypadku:
- test_1: najdłuższy fragment nie ma największej sumy — łapie szukanie najdłuższego zamiast najcięższego.
- test_2: wartość powtórzona sprzed lewego końca — sam wynik nie wykrywa cofnięcia lewego końca (zob. test_7).
- test_3: po powtórce część okna zostaje — łapie kasowanie całego okna.
- test_4: bez powtórek — łapie aktualizację wyniku tylko przy powtórce.
- test_5: sąsiednie duplikaty — łapie złe przesunięcie przy powtórce tuż obok.
- test_6: najlepszy fragment na końcu, po powtórce pierwszego elementu — łapie brak sprawdzenia końcowego okna.
- test_7: po cofnięciu lewego końca przez nieaktualną pozycję kolejna powtórka odejmuje złe elementy (dopisany 2026-11-05).
- test_8 (perf): n = 10^5, okno długości 10^4 przez cały czas — liczenie okna od zera to ok. 10^9 operacji.
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "maximum_erasure_value.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 3, 4, 1, 1, 100, 99],), 200),
    (([1, 2, 3, 2, 1, 5],), 11),
    (([1, 2, 3, 1, 4],), 10),
    (([1, 2, 3, 4],), 10),
    (([2, 2, 2, 3],), 5),
    (([5, 1, 2, 5, 3, 4],), 15),
    (([1, 2, 3, 2, 1, 3, 10],), 16),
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
            got = s.maximumUniqueSubarray(list(args[0]))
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

    # test wydajnościowy: ta sama losowa permutacja 1..10^4 powtórzona 10 razy
    t = len(CASES) + 1
    random.seed(42)
    cycle = list(range(1, 10_001))
    random.shuffle(cycle)
    nums = cycle * 10
    expected = sum(cycle)

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.maximumUniqueSubarray(list(nums))
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n · k)")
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
