"""
LC 1 — Two Sum — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Cel każdego przypadku:
- test_1: [1, 3, 4, 2], 6 — 3 + 3 == 6, ale 3 jest tylko raz; łapie użycie
  tego samego elementu dwa razy (sprawdzenie partnera przed/po zapisie, i == j).
- test_2: [5, 1, 5], 10 — para z dwóch równych wartości na różnych pozycjach;
  łapie słownik, który nadpisuje pozycję albo pomija drugą piątkę.
- test_3: [-3, 4, 3, 90], 0 — liczby ujemne, target 0; łapie założenie o
  dodatnich liczbach (np. pomijanie x > target).
- test_4: [0, 4, 3, 0], 0 — zera; łapie `if d.get(x):` (0 jako indeks albo
  wartość traktowane jak „brak”).
- test_5: [7, 1, 2, 9], 16 — para z pierwszym i ostatnim elementem; łapie
  pętle z off-by-one, które nie dochodzą do końca.
- test_6 (perf): n = 10^5, para na samym końcu — O(n^2) to ~5·10^9 porównań.
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "two_sum.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 3, 4, 2], 6), [2, 3]),
    (([5, 1, 5], 10), [0, 2]),
    (([-3, 4, 3, 90], 0), [0, 2]),
    (([0, 4, 3, 0], 0), [0, 3]),
    (([7, 1, 2, 9], 16), [0, 3]),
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
            got = s.twoSum(list(args[0]), args[1])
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
        if got is not None and sorted(got) == sorted(expected):
            print(f"test_{i}: OK")
        else:
            print(f"test_{i}: FAIL  got={got!r}  expected={expected!r}  args={args!r}")
            failed += 1

    # test wydajnościowy: n - 2 różnych wielokrotności 10 (>= 10, więc żadna para
    # z nich nie daje 4), na końcu para (1, 3), target = 4 — jedyne rozwiązanie.
    t = len(CASES) + 1
    random.seed(7)
    n = 100_000
    nums = random.sample(range(10, 10**9, 10), n - 2) + [1, 3]
    target = 4
    expected = [n - 2, n - 1]

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.twoSum(list(nums), target)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^2)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got is None or sorted(got) != expected:
            print(f"test_{t}: FAIL  zły wynik  got={got!r}")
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
