"""
LC 986 — Interval List Intersections — HIDDEN TESTS
Nie pokazywać dopóki użytkownik nie napisze "skończone".

2026-12-15: rozgrzewka, nowe zadanie (powtórka nr 3 dla LC 88, tablice +
two pointers). Cele: który wskaźnik przesunąć (ten, którego przedział
kończy się wcześniej), styk końców jako przecięcie, jeden długi przedział
przecinający kilka krótkich, pominięcie przedziałów rozłącznych.

Cel każdego przypadku:
- test_1: [[1,2]], [[2,3]] — styk w jednym punkcie → [[2,2]]; łapie `<`
  zamiast `<=` przy sprawdzaniu, czy przecięcie istnieje.
- test_2: [[0,100]], [[1,2],[5,6],[99,101]] — jeden długi przedział
  przecina trzy krótkie; łapie przesuwanie obu wskaźników naraz.
- test_3: [[1,2],[5,6]], [[3,4],[7,8]] — przeplatane, rozłączne → [];
  łapie dopisywanie „przecięcia” z początkiem > końcem.
- test_4: [[1,10],[12,15]], [[2,3],[4,5],[11,13]] → [[2,3],[4,5],[12,13]];
  łapie przesuwanie wskaźnika wg początku przedziału zamiast końca.
- test_5: [[1,3],[4,6]], [[1,3],[4,6]] — równe końce; łapie pętlę, która
  przy remisie nie przesuwa żadnego wskaźnika (TIMEOUT).
- test_6 (perf): 5·10^4 + 5·10^4 przedziałów; porównanie każdej pary to
  O(n·m).
"""
import importlib.util
import os
import random
import signal
import time

_here = os.path.dirname(os.path.abspath(__file__))
_target = os.path.join(_here, "..", "code", "interval_list_intersections.py")
_spec = importlib.util.spec_from_file_location("user_solution", _target)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Solution = _mod.Solution


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def brute(a, b):
    out = []
    for x in a:
        for y in b:
            lo, hi = max(x[0], y[0]), min(x[1], y[1])
            if lo <= hi:
                out.append([lo, hi])
    return sorted(out)


def reference(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if lo <= hi:
            out.append([lo, hi])
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return out


CASES = [
    (([[1, 2]], [[2, 3]]), [[2, 2]]),
    (([[0, 100]], [[1, 2], [5, 6], [99, 101]]), [[1, 2], [5, 6], [99, 100]]),
    (([[1, 2], [5, 6]], [[3, 4], [7, 8]]), []),
    (([[1, 10], [12, 15]], [[2, 3], [4, 5], [11, 13]]), [[2, 3], [4, 5], [12, 13]]),
    (([[1, 3], [4, 6]], [[1, 3], [4, 6]]), [[1, 3], [4, 6]]),
]
for (a_, b_), e in CASES:
    assert brute(a_, b_) == e == reference(a_, b_), (a_, b_, e)


def gen(rng, n):
    pts = sorted(rng.sample(range(10**9), 2 * n))
    return [[pts[2 * k], pts[2 * k + 1]] for k in range(n)]


def run():
    s, failed = Solution(), 0
    signal.signal(signal.SIGALRM, _on_alarm)
    for i, (args, expected) in enumerate(CASES, 1):
        signal.alarm(2)
        try:
            got = s.intervalIntersection([list(x) for x in args[0]], [list(x) for x in args[1]])
        except _Timeout:
            print(f"test_{i}: FAIL  TIMEOUT (>2s) — pętla się nie kończy  args={args!r}")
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
    rng = random.Random(986)
    a, b = gen(rng, 5 * 10**4), gen(rng, 5 * 10**4)
    expected = reference(a, b)
    signal.alarm(20)
    start = time.perf_counter()
    try:
        got = s.intervalIntersection([list(x) for x in a], [list(x) for x in b])
    except _Timeout:
        print(f"test_{t}: FAIL  TIMEOUT (>20s) — prawdopodobnie O(n·m)")
        failed += 1
    except Exception as e:
        print(f"test_{t}: ERROR  {type(e).__name__}: {e}")
        failed += 1
    else:
        elapsed = time.perf_counter() - start
        if got != expected:
            print(f"test_{t}: FAIL  zły wynik (len got={len(got)}, expected={len(expected)})")
            failed += 1
        elif elapsed > 1.0:
            print(f"test_{t}: FAIL  poprawny wynik, ale za wolno ({elapsed:.2f}s > 1.0s)")
            failed += 1
        else:
            print(f"test_{t}: OK  ({elapsed:.3f}s)")
    finally:
        signal.alarm(0)

    total = len(CASES) + 1
    print(f"\n{total - failed}/{total} passed")


if __name__ == "__main__":
    run()
