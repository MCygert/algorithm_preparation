"""
LC 1855 — Maximum Distance Between a Pair of Values — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-12: rozgrzewka, nowe zadanie (powtórka nr 3 dla LC 11, tablice +
two pointers). Cele: tablice różnej długości (odczyt poza zakresem
krótszej), wskaźnik przesuwany zawsze / nigdy, stan po wyjściu z pętli,
wczesne wyjście przy pierwszej niepasującej parze.

Cel każdego przypadku:
- test_1: nums1 dłuższa niż nums2 — odpowiedź 0; łapie pętlę po
  len(nums1) z odczytem nums2[i] → IndexError.
- test_2: [100, 1, 1, 1] / [1] * 6 — odpowiedź 4 (i=1, j=5); i=0 nigdy
  nie pasuje, łapie zatrzymanie się na i=0 albo przesuwanie tylko j.
- test_3: [10, 9] / [5, 4] — odpowiedź 0; żadna para nie pasuje, łapie
  zwrócenie ujemnej odległości albo -1.
- test_4: [100, 5, 5, 5] / [6] * 7 — odpowiedź 5; pierwsza para
  niepasująca, łapie `break` / `return 0` przy pierwszym niepowodzeniu.
- test_5: [50, 40, 3] / [60, 60, 60, 2, 2] — odpowiedź 2; najlepsza
  para w środku nums2, dalsze j już nie pasują — łapie zwracanie
  odległości ostatniej pary zamiast najlepszej.
- test_6: [1] / [9, 8, 7, 6, 5] — odpowiedź 4; jeden element nums1,
  łapie pętlę kończącą się, gdy skończy się nums1, zanim j dojdzie do końca.
- test_7 (perf): n = 10^5 w obu tablicach, nierosnące losowe wartości;
  podwójna pętla to O(n·m).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "max_distance_between_pair.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def brute(a, b):
    best = 0
    for i in range(len(a)):
        for j in range(i, len(b)):
            if a[i] <= b[j]:
                best = max(best, j - i)
    return best


def reference(a, b):
    i = j = best = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            best = max(best, j - i)
            j += 1
        else:
            i += 1
            j = max(j, i)
    return best


CASES = [
    (([10, 9, 8, 1, 1], [10, 9]), 0),
    (([100, 1, 1, 1], [1, 1, 1, 1, 1, 1]), 4),
    (([10, 9], [5, 4]), 0),
    (([100, 5, 5, 5], [6, 6, 6, 6, 6, 6, 6]), 5),
    (([50, 40, 3], [60, 60, 60, 2, 2]), 2),
    (([1], [9, 8, 7, 6, 5]), 4),
]
for (a_, b_), e in CASES:
    assert brute(a_, b_) == e == reference(a_, b_), (a_, b_, e)

_rng = random.Random(7)
for _ in range(3000):
    a_ = sorted((_rng.randint(1, 6) for _ in range(_rng.randint(1, 7))), reverse=True)
    b_ = sorted((_rng.randint(1, 6) for _ in range(_rng.randint(1, 7))), reverse=True)
    assert brute(a_, b_) == reference(a_, b_), (a_, b_)


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.maxDistance(list(args[0]), list(args[1]))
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
    rng = random.Random(1855)
    n = 10**5
    a = sorted((rng.randint(1, 10**5) for _ in range(n)), reverse=True)
    b = sorted((rng.randint(1, 10**5) for _ in range(n)), reverse=True)
    expected = reference(a, b)
    signal.alarm(20)
    start = time.perf_counter()
    try:
        got = s.maxDistance(list(a), list(b))
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(n·m)")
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
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s) — prawdopodobnie O(n·m)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
