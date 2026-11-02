"""
LC 1052 — Grumpy Bookstore Owner — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Mock interview 2026-11-02, wzorzec 3 (sliding window).

Cel każdego przypadku:
- test_1: minutes == len(customers) — jedno okno, łapie wyjście poza zakres.
- test_2: najlepsze okno na samym końcu — łapie off-by-one w górnej granicy `range`.
- test_3: najlepsze okno na samym początku — łapie porównywanie dopiero od drugiego okna.
- test_4: brak złych minut — łapie podwójne liczenie klientów już zadowolonych.
- test_5: okno z największą liczbą klientów nie daje największego zysku — łapie
  wybór okna po samej sumie `customers`, bez patrzenia na `grumpy`.
- test_6: ujemny indeks przy pierwszym przesunięciu okna (`customers[i - minutes]` przy `i < minutes`).
- test_7 (perf): n = 2 * 10^5, minutes = 10^5 — liczenie każdego okna od zera to O(n · minutes).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "grumpy_bookstore_owner.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 3], [1, 1, 1], 3), 6),
    (([5, 1, 1, 9], [0, 1, 0, 1], 1), 15),
    (([9, 1, 1, 5], [1, 0, 1, 0], 1), 15),
    (([1, 2, 3], [0, 0, 0], 2), 6),
    (([10, 1, 1, 1], [0, 1, 1, 0], 2), 13),
    (([9, 1, 1], [1, 0, 1], 1), 10),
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
            got = s.maxSatisfied(list(args[0]), list(args[1]), args[2])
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
    n, minutes = 200_000, 100_000
    customers = [random.randint(0, 1000) for _ in range(n)]
    grumpy = [random.randint(0, 1) for _ in range(n)]
    base = sum(c for c, g in zip(customers, grumpy) if g == 0)
    prefix = [0]
    for c, g in zip(customers, grumpy):
        prefix.append(prefix[-1] + c * g)
    expected = base + max(prefix[i + minutes] - prefix[i] for i in range(n - minutes + 1))

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.maxSatisfied(list(customers), list(grumpy), minutes)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n · minutes)")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(n · minutes)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
