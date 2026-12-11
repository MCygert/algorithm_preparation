"""
LC 2461 — Maximum Sum of Distinct Subarrays With Length K — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-11: rozgrzewka, nowe zadanie (powtórka nr 2 dla LC 1695, sliding
window). Cele: stan okna (liczniki / suma) aktualizowany przy każdym
przesunięciu, a nie liczony od zera; element wypadający z okna nie usuwa
duplikatu, który w oknie zostaje; okno o stałej długości k.

Cel każdego przypadku:
- test_1: [2, 2, 3], k=2 — odpowiedź 5; łapie zbiór zamiast liczników:
  usunięcie wypadającego 2 kasuje też 2, które w oknie zostało.
- test_2: [1, 1, 1, 7, 8, 9], k=3 — odpowiedź 24; najlepsze okno na
  samym końcu, łapie pominięcie ostatniego okna.
- test_3: [3, 1, 2, 3, 5], k=4 — odpowiedź 11; duplikat na obu końcach
  okna, łapie sprawdzanie tylko sąsiednich elementów.
- test_4: [9, 9, 1, 2, 3, 9], k=3 — odpowiedź 14; łapie okno ze
  zmienną długością (przeskok `left` za duplikat i liczenie krótszego okna).
- test_5: [1, 2, 2, 1], k=2 — odpowiedź 3; duplikat w środku, okna
  przed i po nim.
- test_6 (perf): n = 10^5, k = 5·10^4, wartości 1..10^5 z rzadkimi
  duplikatami; `set(nums[i:i+k])` / `sum(nums[i:i+k])` w każdym kroku to
  O(n·k).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "max_sum_distinct_subarrays_length_k.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def brute(nums, k):
    best = 0
    for i in range(len(nums) - k + 1):
        w = nums[i:i + k]
        if len(set(w)) == k:
            best = max(best, sum(w))
    return best


def reference(nums, k):
    counts, total, best = {}, 0, 0
    for i, x in enumerate(nums):
        counts[x] = counts.get(x, 0) + 1
        total += x
        if i >= k:
            y = nums[i - k]
            counts[y] -= 1
            if counts[y] == 0:
                del counts[y]
            total -= y
        if i >= k - 1 and len(counts) == k:
            best = max(best, total)
    return best


CASES = [
    (([2, 2, 3], 2), 5),
    (([1, 1, 1, 7, 8, 9], 3), 24),
    (([3, 1, 2, 3, 5], 4), 11),
    (([9, 9, 1, 2, 3, 9], 3), 14),
    (([1, 2, 2, 1], 2), 3),
]
for (n_, k_), e in CASES:
    assert brute(n_, k_) == e == reference(n_, k_), (n_, k_, e)


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.maximumSubarraySum(list(args[0]), args[1])
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s)  args={args!r}")
            failed += 1
            continue
        except Exception as e:
            print(f"test_{i}: ERROR  {type(e).__name__}: {e}  args={args!r}")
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
    rng = random.Random(2461)
    n, k = 10**5, 5 * 10**4
    nums = rng.sample(range(1, 10**5 + 1), n)
    for _ in range(3):
        a, b = rng.randrange(n), rng.randrange(n)
        nums[a] = nums[b]
    expected = reference(nums, k)
    signal.alarm(20)
    start = time.perf_counter()
    try:
        got = s.maximumSubarraySum(list(nums), k)
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(n·k)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  got={got!r}  expected={expected!r}")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n·k)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
