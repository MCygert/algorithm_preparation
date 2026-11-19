"""
LC 16 — 3Sum Closest — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-11-19: nowe zadanie (powtórka nr 3 dla LC 15), wzorzec 1.

Cel każdego przypadku:
- test_1: [-5, 1, 2, 7, 10], 10 — istnieje trójka o sumie równej target (1+2+7);
  łapie brak obsługi trafienia (pętla przesuwa wskaźnik i gubi idealną sumę).
- test_2: [-10, -4, -1, 3, 8], -12 — ujemny target, najlepsza suma powyżej
  (-11), a nie poniżej (-15); łapie porównanie różnic bez `abs`.
- test_3: [-1000, -1000, -1000, -999], 10000 — najlepsza suma bardzo daleko od
  targetu; łapie magiczną wartość startową (np. 10**4, 9999) zamiast pierwszej
  trójki / inf.
- test_4: [0, 5, 10], 0 — jedyna trójka to 15; łapie wewnętrzny wskaźnik od `i`
  zamiast `i + 1` (ten sam element dwa razy → 0 + 0 + 5).
- test_5: [4, -3, 9, 0, -7, 2], 1 — nieposortowane wejście; łapie brak sortowania.
- test_6: [1, 1, 1, 0], -100 — najlepsza suma = najmniejsza możliwa (0+1+1 = 2);
  łapie złe ruchy wskaźników, gdy suma ciągle za duża.
- test_7 (perf): n = 500 (maks. z LeetCode), losowe wartości z [-1000, 1000] —
  trzy zagnieżdżone pętle O(n³) ≈ 2·10^7 trójek, ~1.3s w Pythonie (limit 0.3s; wzorcowe O(n²) ~0.01s).
"""
import itertools
import random
import signal
import time

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "three_sum_closest.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


CASES = [
    (([-5, 1, 2, 7, 10], 10), 10),
    (([-10, -4, -1, 3, 8], -12), -11),
    (([-1000, -1000, -1000, -999], 10000), -2999),
    (([0, 5, 10], 0), 15),
    (([4, -3, 9, 0, -7, 2], 1), 1),
    (([1, 1, 1, 0], -100), 2),
]


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def _reference(nums, target):
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if abs(total - target) < abs(best - target):
                best = total
            if total < target:
                lo += 1
            elif total > target:
                hi -= 1
            else:
                return total
    return best


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)

    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.threeSumClosest(list(args[0]), args[1])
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
    rng = random.Random(16)
    big = [rng.randint(-1000, 1000) for _ in range(500)]
    big_target = 10_000  # daleko od każdej sumy → brak wczesnego wyjścia
    expected = _reference(big, big_target)

    signal.alarm(10)
    start = time.perf_counter()
    try:
        got = s.threeSumClosest(list(big), big_target)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>10s) — prawdopodobnie O(n^3)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 0.3:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 0.3s) — prawdopodobnie O(n^3)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
