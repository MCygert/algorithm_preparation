"""
LC 1423 — Maximum Points You Can Obtain from Cards — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

Zadanie celowane 2026-11-02, wzorzec 3 (sliding window), cel: ujemny indeks.

Cel każdego przypadku:
- test_1: k == n z różnymi wartościami — trzeba wziąć wszystko; łapie pusty środek i złe granice.
- test_2: najlepiej wszystko z lewej — łapie pominięcie podziału „0 kart z prawej”.
- test_3: najlepiej wszystko z prawej — łapie pominięcie podziału „0 kart z lewej”.
- test_4: po jednej karcie z obu stron — łapie sprawdzanie tylko skrajnych podziałów.
- test_5: pułapka zachłanna — mała karta z lewej odsłania bardzo dużą.
- test_6: `cardPoints[-i]` przy `i = 0` to `cardPoints[0]`, a nie „nic” — łapie zły podział startowy.
- test_7 (perf): n = 2 * 10^5, k = 10^5 — liczenie każdego podziału od zera to O(k^2).
"""
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "max_points_from_cards.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([1, 2, 3], 3), 6),
    (([9, 9, 1, 1, 1], 2), 18),
    (([1, 1, 1, 9, 9], 2), 18),
    (([5, 1, 1, 1, 4], 2), 9),
    (([2, 1000, 1, 1, 1, 1, 3], 2), 1002),
    (([3, 1, 1, 1, 9], 1), 9),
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
            got = s.maxScore(list(args[0]), args[1])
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
    n, k = 200_000, 100_000
    cards = [random.randint(1, 10**4) for _ in range(n)]
    prefix = [0]
    for x in cards:
        prefix.append(prefix[-1] + x)
    expected = max(prefix[left] + prefix[n] - prefix[n - (k - left)] for left in range(k + 1))

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.maxScore(list(cards), k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(k^2)")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 2.0s) — prawdopodobnie O(k^2)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
